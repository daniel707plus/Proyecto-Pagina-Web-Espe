"""Descarga y cataloga la selección reproducible de recursos de la portada."""

import argparse
import csv
import hashlib
import json
import re
import struct
import sys
import time
import zlib
from collections import defaultdict
from dataclasses import dataclass
from html import escape
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

from descargar_original import AGENTE, ESPERA, LIMITE_BYTES, DescargaFallida, guardar, solicitar, url_publica


RAIZ = Path(__file__).resolve().parents[1]
ORIGINAL = RAIZ / "original"
MANIFIESTO = Path(__file__).with_name("recursos-portada.csv")
HOST = "www.espe.edu.ec"
FORMATOS = {
    ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
    ".webp": "image/webp", ".svg": "image/svg+xml", ".woff": "font/woff",
    ".woff2": "font/woff2", ".ttf": "font/ttf",
    ".mp4": "video/mp4", ".webm": "video/webm",
}
MIME_ALTERNATIVOS = {
    ".woff": {"application/font-woff", "application/x-font-woff"},
    ".woff2": {"application/font-woff2", "application/x-font-woff2"},
    ".ttf": {"application/x-font-ttf", "application/font-sfnt"},
}


@dataclass(frozen=True)
class Seleccion:
    grupo: str
    seccion: str
    nombre: str
    url: str

    @property
    def extension(self):
        return Path(self.nombre).suffix

    @property
    def ruta(self):
        carpeta = Path("assets") / self.grupo / "terceros-local"
        if self.grupo in {"imagenes", "videos"}:
            carpeta /= self.seccion
        return carpeta / self.nombre


def leer_manifiesto():
    with MANIFIESTO.open(encoding="utf-8", newline="") as archivo:
        seleccion = [Seleccion(**fila) for fila in csv.DictReader(archivo)]
    rutas, urls = set(), set()
    tipos = {"imagenes": "image/", "iconos": "image/", "fuentes": "font/", "videos": "video/"}
    for item in seleccion:
        url = urlsplit(item.url)
        mime = FORMATOS.get(item.extension, "")
        tipo = tipos.get(item.grupo)
        nombre_valido = re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.[a-z0-9]+", item.nombre)
        if (
            tipo is None
            or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", item.seccion)
            or not nombre_valido or not mime.startswith(tipo)
            or url.hostname != HOST or url_publica(item.url, item.url) != item.url
            or not url.path.startswith(("/wp-content/uploads/", "/wp-content/plugins/"))
            or Path(url.path).suffix.lower() != item.extension
        ):
            raise ValueError(f"Entrada inválida del manifiesto: {item.nombre}")
        if item.ruta in rutas or item.url in urls:
            raise ValueError(f"Ruta o URL repetida en el manifiesto: {item.nombre}")
        rutas.add(item.ruta)
        urls.add(item.url)
    return seleccion


class SinRedirecciones(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Descargador:
    def __init__(self):
        self.cliente = build_opener(SinRedirecciones())
        self.robots = None

    def obtener(self, item):
        if self.robots is None:
            try:
                datos = solicitar(f"https://{HOST}/robots.txt", "robots")
            except DescargaFallida as error:
                self.robots = str(error)
            else:
                self.robots = RobotFileParser()
                self.robots.parse(datos.decode("utf-8", errors="replace").splitlines())
        if isinstance(self.robots, str):
            raise DescargaFallida(f"No se pudo consultar robots.txt ({self.robots})")
        if not self.robots.can_fetch(AGENTE, item.url):
            raise DescargaFallida("Excluido por robots.txt")

        legitimos = {FORMATOS[item.extension]} | MIME_ALTERNATIVOS.get(item.extension, set())
        solicitud = Request(item.url, headers={"User-Agent": AGENTE, "Accept-Encoding": "identity"})
        for intento in range(2):
            try:
                with self.cliente.open(solicitud, timeout=ESPERA) as respuesta:
                    mime = respuesta.headers.get_content_type()
                    if mime not in legitimos:
                        raise DescargaFallida(f"Tipo HTTP inesperado ({mime})")
                    if respuesta.headers.get("Content-Encoding", "identity").lower() != "identity":
                        raise DescargaFallida("Codificación HTTP inesperada")
                    datos = respuesta.read(LIMITE_BYTES + 1)
                    if len(datos) > LIMITE_BYTES:
                        raise DescargaFallida("El recurso supera el tamaño máximo")
                    return datos
            except HTTPError as error:
                codigo = error.code
                error.close()
                if codigo not in {500, 502, 503, 504} or intento == 1:
                    raise DescargaFallida(f"HTTP {codigo}") from None
            except (URLError, OSError, HTTPException) as error:
                if intento == 1:
                    raise DescargaFallida(f"Error de red ({type(error).__name__})") from None
            time.sleep(0.75)


def dimensiones_jpeg(datos):
    if not datos.startswith(b"\xff\xd8") or not datos.rstrip(b"\0").endswith(b"\xff\xd9"):
        raise ValueError("Marcadores JPEG incompletos")
    posicion = 2
    inicios = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    while posicion + 4 < len(datos) and datos[posicion] == 255:
        while posicion < len(datos) and datos[posicion] == 255:
            posicion += 1
        if posicion + 3 >= len(datos):
            break
        tipo = datos[posicion]
        posicion += 1
        longitud = int.from_bytes(datos[posicion:posicion + 2], "big")
        if longitud < 2 or posicion + longitud > len(datos):
            break
        if tipo in inicios and longitud >= 7:
            alto, ancho = struct.unpack_from(">HH", datos, posicion + 3)
            return ancho, alto
        if tipo == 0xDA:
            break
        posicion += longitud
    raise ValueError("Cabecera de dimensiones JPEG ausente")


def dimensiones_png(datos):
    if not datos.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"):
        raise ValueError("Cabecera PNG inválida")
    posicion = 8
    while posicion + 12 <= len(datos):
        longitud, tipo = struct.unpack_from(">I4s", datos, posicion)
        final = posicion + 8 + longitud
        if final + 4 > len(datos):
            break
        crc, = struct.unpack_from(">I", datos, final)
        if zlib.crc32(datos[posicion + 4:final]) != crc:
            raise ValueError("CRC PNG incorrecto")
        if tipo == b"IEND" and longitud == 0 and final + 4 == len(datos):
            return struct.unpack_from(">II", datos, 16)
        posicion = final + 4
    raise ValueError("PNG incompleto")


def dimensiones_webp(datos):
    if len(datos) < 30 or datos[:4] != b"RIFF" or datos[8:12] != b"WEBP":
        raise ValueError("Cabecera WebP inválida")
    if int.from_bytes(datos[4:8], "little") + 8 != len(datos):
        raise ValueError("Longitud WebP inválida")
    tipo = datos[12:16]
    if tipo == b"VP8X":
        return tuple(1 + int.from_bytes(datos[i:i + 3], "little") for i in (24, 27))
    if tipo == b"VP8L" and datos[20] == 47:
        bits = int.from_bytes(datos[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if tipo == b"VP8 " and datos[23:26] == b"\x9d\x01\x2a":
        return tuple(valor & 0x3FFF for valor in struct.unpack_from("<HH", datos, 26))
    raise ValueError("Bloque WebP desconocido")


def dimensiones_svg(datos):
    try:
        raiz = ElementTree.fromstring(datos)
    except ElementTree.ParseError as error:
        raise ValueError("XML SVG inválido") from error
    if raiz.tag not in {"svg", "{http://www.w3.org/2000/svg}svg"}:
        raise ValueError("El XML no contiene un elemento SVG")
    medidas = [re.fullmatch(r"(\d+(?:\.\d+)?)(?:px)?", raiz.get(eje, "")) for eje in ("width", "height")]
    if all(medidas):
        return tuple(float(medida[1]) for medida in medidas)
    vista = raiz.get("viewBox", "").replace(",", " ").split()
    return tuple(float(valor) for valor in vista[2:]) if len(vista) == 4 else ()


def validar_fuente(datos, extension):
    if extension in {".woff", ".woff2"}:
        firma, minimo = (b"wOFF", 44) if extension == ".woff" else (b"wOF2", 48)
        if len(datos) < minimo or datos[:4] != firma or int.from_bytes(datos[8:12], "big") != len(datos):
            raise ValueError("Cabecera o longitud WOFF inválida")
    else:
        if len(datos) < 12 or datos[:4] not in {b"\x00\x01\x00\x00", b"true"}:
            raise ValueError("Cabecera de fuente TTF inválida")
        cantidad, = struct.unpack_from(">H", datos, 4)
        if not cantidad or 12 + 16 * cantidad > len(datos):
            raise ValueError("Directorio de tablas TTF inválido")
        for indice in range(cantidad):
            inicio, longitud = struct.unpack_from(">II", datos, 20 + 16 * indice)
            if inicio + longitud > len(datos):
                raise ValueError("Tabla TTF incompleta")
    return ()


def validar(datos, extension):
    validadores = {
        ".jpg": dimensiones_jpeg, ".jpeg": dimensiones_jpeg, ".png": dimensiones_png,
        ".webp": dimensiones_webp, ".svg": dimensiones_svg,
    }
    if not datos or len(datos) > LIMITE_BYTES:
        raise ValueError("Tamaño de archivo inválido")
    if extension == ".mp4":
        if datos[4:8] != b"ftyp" or not 16 <= int.from_bytes(datos[:4], "big") <= len(datos):
            raise ValueError("Cabecera MP4 inválida")
        return ()
    if extension == ".webm":
        if not datos.startswith(b"\x1a\x45\xdf\xa3") or b"\x42\x82\x84webm" not in datos[:64]:
            raise ValueError("Cabecera WebM inválida")
        return ()
    if extension not in validadores:
        return validar_fuente(datos, extension)
    dimensiones = validadores[extension](datos)
    if dimensiones and min(dimensiones) <= 0:
        raise ValueError("Dimensiones inválidas")
    return dimensiones


def registro_anterior(archivo):
    try:
        datos = json.loads(archivo.read_text(encoding="utf-8"))
        return {fila["url"]: fila for fila in datos["recursos"] if fila.get("ruta")}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def preparar(item, anterior, descargador, contenidos):
    destino = item.ruta.as_posix()
    conocido = anterior.get(item.url, {})
    rutas = [destino]
    ruta_previa = conocido.get("ruta")
    if ruta_previa in contenidos.values() and ruta_previa != destino:
        rutas.append(ruta_previa)

    for ruta in rutas:
        try:
            datos = (RAIZ / ruta).read_bytes()
            dimensiones = validar(datos, item.extension)
        except (OSError, ValueError):
            continue
        huella = hashlib.sha256(datos).hexdigest()
        if conocido.get("sha256", huella) == huella:
            return metadatos(destino, ruta, huella, datos, dimensiones, "omitido", contenidos)

    datos = descargador.obtener(item)
    dimensiones = validar(datos, item.extension)
    huella = hashlib.sha256(datos).hexdigest()
    ruta_existente = contenidos.get(huella)
    if ruta_existente is None:
        archivo = RAIZ / destino
        archivo.parent.mkdir(parents=True, exist_ok=True)
        guardar(archivo, datos)
    return metadatos(destino, ruta_existente or destino, huella, datos, dimensiones, "descargado", contenidos)


def metadatos(destino, ruta, huella, datos, dimensiones, estado, contenidos):
    canonica = contenidos.setdefault(huella, ruta)
    return {
        "estado": estado, "ruta": canonica, "duplicado": canonica != destino,
        "sha256": huella, "bytes": len(datos), "dimensiones": dimensiones,
    }


def crear_catalogo(resultados):
    grupos = defaultdict(list)
    for fila in resultados:
        grupos[(fila["grupo"], fila["seccion"])].append(fila)
    partes = [
        """<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Recursos de la portada ESPE</title>
<style>
body{margin:2rem;background:#f0f1f2;color:#222;font:16px system-ui}
.lista{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:12px}
article{background:white;border:1px solid #ccc;padding:12px;overflow-wrap:anywhere}
img{display:block;width:100%;height:125px;object-fit:contain;background:#e6e7e9}
p{margin:.45rem 0}code{font-size:.82rem}
</style><h1>Recursos de la portada ESPE</h1><p>Rutas relativas a la carpeta de cada clon.</p>""",
    ]
    for (grupo, seccion), filas in grupos.items():
        partes.append(f'<section><h2>{escape(grupo.title())} · {escape(seccion.title())}</h2><div class="lista">')
        for fila in filas:
            nombre = escape(fila["nombre"])
            formato = Path(fila["nombre"]).suffix[1:].upper()
            partes.append(f"<article><h3>{nombre}</h3>")
            if fila.get("ruta"):
                ruta = escape("../" + fila["ruta"], quote=True)
                if grupo != "fuentes":
                    partes.append(f'<img src="{ruta}" alt="{nombre}" loading="lazy">')
                dimensiones = " × ".join(f"{v:g}" for v in fila["dimensiones"]) or "—"
                partes.append(f"<p>{dimensiones} · {formato} · {fila['bytes']:,} bytes</p><p><code>{ruta}</code></p>")
                if fila["duplicado"]:
                    partes.append("<p>Comparte el archivo de la ruta indicada.</p>")
            else:
                partes.append(f'<p>{formato} · {escape(fila["error"])}</p>')
            partes.append("</article>")
        partes.append("</div></section>")
    partes.append("</html>\n")
    guardar(ORIGINAL / "catalogo-recursos.html", "\n".join(partes).encode("utf-8"))


def principal():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--videos", action="store_true", help="Descarga solo los videos del carrusel.")
    videos = parser.parse_args().videos
    seleccion = [item for item in leer_manifiesto() if (item.grupo == "videos") == videos]
    if videos:
        registro = RAIZ / "assets" / "videos" / "terceros-local" / "descarga-videos.json"
    else:
        registro = ORIGINAL / "descarga-recursos.json"
    registro.parent.mkdir(parents=True, exist_ok=True)
    anterior = registro_anterior(registro)
    descargador, contenidos = Descargador(), {}
    resultados = []
    inicio = time.monotonic()
    for item in seleccion:
        fila = dict(vars(item))
        try:
            fila.update(preparar(item, anterior, descargador, contenidos))
            if fila["estado"] == "descargado":
                time.sleep(0.12)
        except (DescargaFallida, OSError, ValueError) as error:
            fila.update(estado="fallido", error=str(error))
        resultados.append(fila)

    unicos = {fila["ruta"]: fila["bytes"] for fila in resultados if fila.get("ruta")}
    resumen = {
        "seleccionados": len(seleccion),
        "archivos_unicos": len(unicos),
        "peso_bytes": sum(unicos.values()),
        "omitidos_validos": sum(f["estado"] == "omitido" for f in resultados),
        "obtenidos_en_esta_ejecucion": sum(f["estado"] == "descargado" for f in resultados),
        "duplicados_descartados": sum(f.get("duplicado", False) for f in resultados),
        "fallidos": sum(f["estado"] == "fallido" for f in resultados),
        "duracion_segundos": round(time.monotonic() - inicio, 2),
    }
    guardar(registro, (json.dumps({"resumen": resumen, "recursos": resultados}, ensure_ascii=False, indent=2) + "\n").encode())
    if not videos:
        crear_catalogo(resultados)
    print(json.dumps(resumen, indent=2))
    for fila in resultados:
        if fila["estado"] == "fallido":
            print(f"{fila['nombre']}: {fila['error']}", file=sys.stderr)
    return 1 if resumen["fallidos"] else 0


if __name__ == "__main__":
    sys.exit(principal())
