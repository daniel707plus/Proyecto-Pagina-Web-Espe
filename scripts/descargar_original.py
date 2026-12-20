"""Guarda el HTML y el CSS públicos de la portada de la ESPE para análisis local."""

import csv
import hashlib
import json
import re
import sys
import time
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timezone
from html.parser import HTMLParser
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, quote, urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from urllib.robotparser import RobotFileParser


PORTADA = "https://www.espe.edu.ec/"
ORIGINAL = Path(__file__).resolve().parents[1] / "original"
AGENTE = "ESPE-Portada-Academica/1.0"
ESPERA = 12
LIMITE_BYTES = 12 * 1024 * 1024
LIMITE_CSS = 40
TIPOS = {
    "stylesheet": "css", "script": "javascript", "image": "imagen",
    "font": "fuente", "media": "multimedia",
}
EXTENSIONES = {
    "imagen": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".avif", ".bmp"},
    "fuente": {".woff", ".woff2", ".ttf", ".eot", ".otf"},
    "multimedia": {".mp4", ".webm", ".ogg", ".ogv", ".mp3", ".wav", ".m4a", ".mov", ".m3u8"},
    "javascript": {".js", ".mjs"},
    "css": {".css"},
}
TIPO_POR_EXTENSION = {
    extension: tipo for tipo, extensiones in EXTENSIONES.items() for extension in extensiones
}
URL_CSS = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^)'"\s]+))\s*\)""", re.I)
IMPORTACION_CSS = re.compile(
    r"""@import\s+(?:url\(\s*(?:"([^"]*)"|'([^']*)'|([^)'"\s]+))\s*\)|"([^"]*)"|'([^']*)')""",
    re.I,
)
ETIQUETAS_CERRADAS = {"video", "audio", "picture"}


def url_publica(referencia, base):
    referencia = referencia.strip()
    if not referencia or referencia.startswith(("#", "data:", "blob:")):
        return None
    try:
        url = urlsplit(urljoin(base, referencia))
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            return None
        if url.port not in (None, 443) or any(c in url.path for c in "\\;<>{}"):
            return None
        if re.search(r"/(?:linear|radial|conic)-gradient(?:\(|%28)", url.path, re.I):
            return None
        if re.search(r"(?:^|[./_-])(?:login(?:prod)?|auth(?:enticationendpoint)?|saml|oauth|sso)(?:[./_-]|$)",
                     url.hostname + url.path, re.I):
            return None
        consulta = [
            (clave, valor) for clave, valor in parse_qsl(url.query)
            if clave in {"v", "ver", "t"} and re.fullmatch(r"[\w.-]{1,32}", valor, re.ASCII)
        ]
        ruta = quote(url.path or "/", safe="/!$&'()*+,-.:=@_~%")
        return urlunsplit(("https", url.hostname, ruta, urlencode(consulta), ""))
    except ValueError:
        return None


def ambito_descarga(url, tipo):
    partes = urlsplit(url)
    if tipo == "robots":
        return partes.hostname in {"www.espe.edu.ec", "chatbot.espe.edu.ec"} and partes.path == "/robots.txt"
    if tipo == "html":
        return url == PORTADA
    if tipo == "css":
        if partes.hostname == "chatbot.espe.edu.ec":
            return partes.path == "/widget.css"
        return (
            partes.hostname == "www.espe.edu.ec"
            and partes.path.startswith(("/wp-content/", "/wp-includes/"))
            and partes.path.lower().endswith(".css")
        )
    return False


class DescargaFallida(Exception):
    pass


class RedireccionesPublicas(HTTPRedirectHandler):
    max_redirections = 3

    def __init__(self, tipo):
        self.tipo = tipo

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        limpia = url_publica(newurl, req.full_url)
        if limpia is None or not ambito_descarga(limpia, self.tipo):
            raise DescargaFallida("Redirección fuera del alcance público permitido")
        return super().redirect_request(req, fp, code, msg, headers, limpia)


def solicitar(url, tipo):
    if not ambito_descarga(url, tipo):
        raise DescargaFallida("URL fuera del alcance de descarga")
    cliente = build_opener(RedireccionesPublicas(tipo))
    solicitud = Request(url, headers={"User-Agent": AGENTE, "Accept-Encoding": "identity"})
    for intento in range(2):
        try:
            with cliente.open(solicitud, timeout=ESPERA) as respuesta:
                mime = respuesta.headers.get_content_type()
                mime_esperado = {"html": "text/html", "css": "text/css"}.get(tipo)
                if mime_esperado and mime != mime_esperado:
                    raise DescargaFallida("Tipo de contenido inesperado")
                if respuesta.headers.get("Content-Encoding", "identity").lower() != "identity":
                    raise DescargaFallida("Codificación HTTP inesperada")
                datos = respuesta.read(LIMITE_BYTES + 1)
                if len(datos) > LIMITE_BYTES:
                    raise DescargaFallida("Supera el límite de tamaño por archivo")
                if not datos and tipo != "robots":
                    raise DescargaFallida("Respuesta sin contenido")
                return datos
        except HTTPError as error:
            codigo = error.code
            error.close()
            if tipo == "robots" and codigo in {404, 410}:
                return b""
            if codigo not in {500, 502, 503, 504} or intento == 1:
                raise DescargaFallida(f"HTTP {codigo}") from None
        except (URLError, OSError, HTTPException) as error:
            if intento == 1:
                raise DescargaFallida(f"Error de red ({type(error).__name__})") from None
        time.sleep(0.75)


class Descargador:
    def __init__(self):
        self.robots = {}

    def descargar(self, url, tipo):
        host = urlsplit(url).hostname
        if host not in self.robots:
            lector = RobotFileParser()
            try:
                politica = solicitar(f"https://{host}/robots.txt", "robots")
            except DescargaFallida as error:
                self.robots[host] = f"No se pudo comprobar robots.txt ({error})"
            else:
                lector.parse(politica.decode("utf-8", errors="replace").splitlines())
                self.robots[host] = lector
        lector = self.robots[host]
        if isinstance(lector, str):
            raise DescargaFallida(lector)
        if not lector.can_fetch(AGENTE, url):
            raise DescargaFallida("Excluido por robots.txt")
        return solicitar(url, tipo)


@dataclass
class Recurso:
    tipo: str
    url: str
    archivo: str
    ubicacion: str = ""
    bytes: int | None = None
    estado: str = "solo inventariado"
    notas: set[str] = field(default_factory=set)


class Inventario(dict):
    def agregar(self, referencia, base, tipo=None, nota=""):
        url = url_publica(referencia, base)
        if not url:
            return
        archivo = Path(urlsplit(url).path).name or "index.html"
        tipo = tipo or TIPO_POR_EXTENSION.get(Path(archivo).suffix.lower())
        if tipo is None:
            return
        recurso = self.setdefault(url, Recurso(tipo, url, archivo))
        if tipo == "css" or recurso.tipo == "recurso":
            recurso.tipo = tipo
        if nota:
            recurso.notas.add(nota)
        if re.search(r"logo|escudo|espe[-_](?:vertical|horizontal)", archivo, re.I):
            recurso.notas.add("Logotipo o escudo")
        if "banner" in archivo.lower():
            recurso.notas.add("Banner")


def explorar_css(texto, base, inventario):
    texto = re.sub(r"/\*.*?\*/", "", texto, flags=re.S)
    for expresion, tipo, nota in (
        (IMPORTACION_CSS, "css", "Importación CSS"),
        (URL_CSS, None, "Referencia dentro de CSS"),
    ):
        for coincidencia in expresion.finditer(texto):
            referencia = next((valor for valor in coincidencia.groups() if valor), "")
            if referencia:
                tipo_recurso = tipo or TIPO_POR_EXTENSION.get(
                    Path(referencia.split("?")[0].split("#")[0]).suffix.lower(), "recurso"
                )
                inventario.agregar(referencia, base, tipo_recurso, nota)


class PortadaHTML(HTMLParser):
    def __init__(self, inventario):
        super().__init__(convert_charrefs=True)
        self.inventario = inventario
        self.elementos = 0
        self.en_estilo = False
        self.contexto = []

    def agregar(self, url, tipo=None, nota=""):
        self.inventario.agregar(url, PORTADA, tipo, nota)

    def handle_starttag(self, etiqueta, atributos):
        self.elementos += 1
        datos = {clave: valor or "" for clave, valor in atributos}
        if etiqueta in ETIQUETAS_CERRADAS:
            self.contexto.append(etiqueta)
        descripcion = " ".join(datos.get(k, "") for k in ("src", "data-src", "alt", "class", "id"))
        notas_imagen = [
            palabra for palabra, patron in (
                ("Logotipo", r"logo"), ("Banner", r"banner"), ("Icono", r"icon|favicon"),
                ("Fondo", r"background|fondo"),
            ) if re.search(patron, descripcion, re.I)
        ]
        nota = ", ".join(notas_imagen)
        if etiqueta == "link":
            relacion = datos.get("rel", "").lower().split()
            tipo = TIPOS.get(datos.get("as"))
            if "stylesheet" in relacion:
                tipo = "css"
            elif any("icon" in parte for parte in relacion):
                tipo, nota = "imagen", "Icono"
            elif "preload" not in relacion and "modulepreload" not in relacion:
                tipo = None
            elif "modulepreload" in relacion:
                tipo = "javascript"
            if tipo:
                self.agregar(datos.get("href", ""), tipo, nota or "Etiqueta link de la portada")
        elif etiqueta in {"img", "image", "source", "video", "audio", "script"}:
            tipo = {
                "img": "imagen", "image": "imagen",
                "video": "multimedia", "audio": "multimedia", "script": "javascript",
                "source": "multimedia" if self.contexto and self.contexto[-1] != "picture" else "imagen",
            }[etiqueta]
            for clave in ("src", "data-src", "data-lazy-src", "data-original", "href", "xlink:href"):
                self.agregar(datos.get(clave, ""), tipo, nota)
            for clave in ("srcset", "data-srcset", "data-lazy-srcset"):
                candidatos = datos.get(clave, "").strip()
                if candidatos and not candidatos.startswith("data:"):
                    for candidato in candidatos.split(","):
                        self.agregar(candidato.strip().partition(" ")[0], tipo, nota)
            self.agregar(datos.get("poster", ""), "imagen", "Póster multimedia")
        elif etiqueta == "meta":
            propiedad = datos.get("property", "").lower()
            if propiedad in {"og:image", "og:image:secure_url", "og:image:url"}:
                self.agregar(datos.get("content", ""), "imagen", "Imagen de previsualización")
        elif etiqueta == "iframe":
            for clave in ("src", "data-src", "data-lazy-src"):
                candidato = datos.get(clave, "")
                if re.search(r"(?:youtube(?:-nocookie)?\.com|player\.vimeo\.com)/", candidato, re.I):
                    self.agregar(candidato, "multimedia", "Reproductor externo identificado")
        elif etiqueta == "style":
            self.en_estilo = True
        if datos.get("style"):
            explorar_css(datos["style"], PORTADA, self.inventario)
        for clave, valor in datos.items():
            if clave in {"data-background", "data-bg", "data-bg-src", "data-bg-webp"}:
                self.agregar(valor, "imagen", "Fondo")
            elif clave == "data-settings" and valor:
                configuracion = valor.replace("\\/", "/")
                for referencia in re.findall(r"""https://[^\s"'\\<>,]+""", configuracion):
                    self.agregar(referencia, nota="Configuración de un componente de la portada")

    def handle_data(self, datos):
        if self.en_estilo:
            explorar_css(datos, PORTADA, self.inventario)

    def handle_endtag(self, etiqueta):
        if etiqueta == "style":
            self.en_estilo = False
        if self.contexto and etiqueta == self.contexto[-1]:
            self.contexto.pop()


def contar_html(datos, inventario):
    parser = PortadaHTML(inventario)
    parser.feed(datos.decode("utf-8-sig", errors="replace"))
    parser.close()
    return parser.elementos


def incorporar_captura(inventario):
    archivo = ORIGINAL / "recursos-playwright.json"
    if not archivo.is_file():
        return None
    captura = json.loads(archivo.read_text(encoding="utf-8"))
    if captura["pagina"] != PORTADA:
        raise ValueError("La captura de Playwright corresponde a otra página")
    for entrada in captura["recursos"]:
        tipo = TIPOS.get(entrada.get("kind"))
        if not tipo:
            continue
        url = url_publica(entrada["url"], PORTADA)
        if not url:
            continue
        inventario.agregar(url, PORTADA, tipo, "Detectado con Playwright")
        recurso = inventario[url]
        estado = entrada.get("status", "")
        if re.fullmatch(r"HTTP [1-5]\d\d|fallo de red en el navegador|inventariado sin transferir", estado):
            recurso.notas.add(estado)
        longitud = entrada.get("bytes")
        if type(longitud) is int and longitud >= 0 and estado == "HTTP 200":
            recurso.bytes = longitud
            recurso.notas.add("Tamaño informado por Content-Length del navegador")
    return captura["capturado_en"]


def guardar(destino, datos):
    temporal = destino.with_suffix(destino.suffix + ".tmp")
    temporal.write_bytes(datos)
    temporal.replace(destino)


def descargar_estilos(descargador, inventario):
    procesados = set()
    solicitudes = 0
    total_lineas = 0
    while pendientes := [
        recurso for recurso in inventario.values()
        if recurso.tipo == "css" and recurso.url not in procesados
    ]:
        for recurso in pendientes:
            procesados.add(recurso.url)
            if not ambito_descarga(recurso.url, "css"):
                recurso.notas.add("CSS fuera del alcance de descarga")
                continue
            if solicitudes >= LIMITE_CSS:
                recurso.estado = "no obtenido"
                recurso.notas.add("Límite de solicitudes CSS")
                continue
            solicitudes += 1
            try:
                datos = descargador.descargar(recurso.url, "css")
            except DescargaFallida as error:
                recurso.estado = "no obtenido"
                recurso.notas.add(str(error))
                continue
            nombre_base = re.sub(r"[^A-Za-z0-9._-]", "-", Path(recurso.archivo).stem)[:80]
            sufijo = hashlib.sha256(recurso.url.encode()).hexdigest()[:16]
            destino = ORIGINAL / "css" / f"{nombre_base}-{sufijo}.css"
            guardar(destino, datos)
            recurso.ubicacion = destino.relative_to(ORIGINAL.parent).as_posix()
            recurso.estado = "descargado"
            recurso.bytes = len(datos)
            recurso.notas.discard("Tamaño informado por Content-Length del navegador")
            total_lineas += len(datos.splitlines())
            explorar_css(datos.decode("utf-8", errors="replace"), recurso.url, inventario)
            time.sleep(0.2)
    return total_lineas


def guardar_inventario(inventario):
    destino = ORIGINAL / "inventario-recursos.csv"
    temporal = destino.with_suffix(".csv.tmp")
    with temporal.open("w", encoding="utf-8-sig", newline="") as archivo:
        filas = csv.writer(archivo)
        filas.writerow(("tipo", "url_publica", "nombre_archivo", "ubicacion_local",
                        "bytes", "estado_descarga", "observaciones"))
        for recurso in sorted(inventario.values(), key=lambda fila: (fila.tipo, fila.url)):
            filas.writerow((recurso.tipo, recurso.url, recurso.archivo, recurso.ubicacion,
                            recurso.bytes, recurso.estado, " | ".join(sorted(recurso.notas))))
    temporal.replace(destino)


def principal():
    (ORIGINAL / "css").mkdir(parents=True, exist_ok=True)
    inventario = Inventario()
    descargador = Descargador()
    html = descargador.descargar(PORTADA, "html")
    guardar(ORIGINAL / "index.html", html)
    inventario[PORTADA] = Recurso(
        "html", PORTADA, "index.html", "original/index.html", len(html), "descargado",
    )
    estadisticas = {
        "fecha_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "html_original": {"bytes": len(html), "lineas": len(html.splitlines()),
                          "elementos": contar_html(html, inventario)},
        "captura_playwright_utc": incorporar_captura(inventario),
        "html_renderizado": None,
    }
    renderizado = ORIGINAL / "index-renderizado.html"
    if renderizado.is_file():
        datos = renderizado.read_bytes()
        estadisticas["html_renderizado"] = {
            "bytes": len(datos), "lineas": len(datos.splitlines()),
            "elementos": contar_html(datos, inventario),
        }
    lineas_css = descargar_estilos(descargador, inventario)
    descargados = [r for r in inventario.values() if r.tipo == "css" and r.estado == "descargado"]
    estadisticas.update(
        css_descargado={"archivos": len(descargados), "bytes": sum(r.bytes for r in descargados),
                        "lineas": lineas_css},
        recursos_unicos=len(inventario),
        identificados_por_tipo=dict(sorted(Counter(r.tipo for r in inventario.values()).items())),
        estados=dict(sorted(Counter(r.estado for r in inventario.values()).items())),
        no_obtenidos=[
            {"url": r.url, "observaciones": sorted(r.notas)}
            for r in inventario.values() if r.estado == "no obtenido"
        ],
    )
    guardar_inventario(inventario)
    resultado = json.dumps(estadisticas, ensure_ascii=True, indent=2)
    guardar(ORIGINAL / "estadisticas.json", (resultado + "\n").encode())
    print(resultado)


if __name__ == "__main__":
    try:
        principal()
    except DescargaFallida as error:
        sys.exit(f"No se pudo obtener la portada: {error}")

