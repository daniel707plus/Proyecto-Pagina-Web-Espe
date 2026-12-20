# Copia local de la portada de la ESPE

Captura del **20 de diciembre de 2026**. Playwright MCP y Edge 159 observaron la red y guardaron el DOM a las **22:11 UTC**. Python obtuvo el HTML y el CSS a las **22:14 UTC**. La navegación se limitó a la portada. [Portal público de referencia](https://www.espe.edu.ec/)

## Resultados comprobados

| Métrica | Resultado |
|---|---:|
| HTML original | 916 796 bytes |
| Líneas del HTML original | 3 267 |
| Elementos del HTML original | 6 199 |
| HTML renderizado | 956 860 bytes |
| Líneas del HTML renderizado | 2 942 |
| Elementos del HTML renderizado | 6 809 |
| Hojas CSS descargadas | 2 |
| Tamaño total de los CSS descargados | 2 844 407 bytes |
| Líneas físicas de CSS | 34 |
| Scripts JavaScript identificados | 57 |
| Imágenes identificadas | 330 |
| Fuentes identificadas | 32 |
| Recursos multimedia identificados | 3 |
| URL únicas en el inventario | 425 |
| Recursos descargados del inventario | 3 |
| Recursos solo inventariados | 422 |
| Descargas de HTML y CSS que fallaron | 0 |

El HTML y las dos hojas CSS se guardaron como bytes de respuesta sin reformatear. Los CSS corresponden al archivo de LiteSpeed y a los estilos del aviso de Complianz. El conteo de elementos registra etiquetas de apertura, incluidas las que aparecen en plantillas embebidas. Las líneas son físicas. Un archivo minificado puede concentrar muchas reglas en una sola línea.

El inventario combina referencias del HTML recibido, el DOM renderizado, los CSS descargados y la red del navegador. Identifica logotipos, banners, iconos y fondos cuando su referencia aporta evidencia. Los tamaños descargados se miden en disco. Si se usa `Content-Length` de una respuesta del navegador, se registra en las observaciones. El DOM renderizado es un artefacto derivado de la misma URL que el HTML original y no aumenta el total de URL únicas.

## Reproducir la descarga

Desde la raíz del repositorio, con Python 3.10 o posterior y acceso a Internet:

```sh
python scripts/descargar_original.py
```

El script usa la biblioteca estándar, consulta `robots.txt` y limita los tiempos de espera y los reintentos. Genera `original/index.html`, las hojas de `original/css/`, `original/inventario-recursos.csv` y `original/estadisticas.json`. El sufijo del nombre de cada hoja se deriva de su URL para evitar colisiones. Las importaciones CSS se consideran dentro del alcance previsto. Los scripts, las imágenes, las fuentes y los archivos multimedia quedan inventariados para fases posteriores.

### Captura renderizada opcional

Python puede descargar y medir el HTML servido y los estilos por sí solo. Para reproducir el DOM renderizado y las referencias observadas en tiempo de ejecución se necesita **Playwright MCP con Microsoft Edge**. Ejecuta este fragmento en la herramienta de código de Playwright MCP y vuelve a ejecutar el comando de Python. Si la herramienta guarda los archivos en otro directorio, coloca ambos resultados en `original/` antes de ejecutar Python.

```javascript
async (page) => {
  const url = 'https://www.espe.edu.ec/';
  const clases = new Set(['stylesheet', 'script', 'image', 'font', 'media']);
  const recursos = new Map();
  const edge = await page.context().browser().browserType()
    .launch({ channel: 'msedge', headless: true });
  try {
    const contexto = await edge.newContext({
      viewport: { width: 1920, height: 1080 }, serviceWorkers: 'block', acceptDownloads: true,
    });
    const portada = await contexto.newPage();
    const limpiar = (valor) => {
      const publica = new URL(valor);
      if (publica.protocol !== 'https:' || publica.username || publica.password) return null;
      publica.hash = '';
      for (const [clave, dato] of [...publica.searchParams]) {
        if (!/^(v|ver|t)$/.test(clave) || !/^[\w.-]{1,32}$/.test(dato)) {
          publica.searchParams.delete(clave);
        }
      }
      return publica.href;
    };
    await portada.route('**/*', async (ruta) => {
      const solicitud = ruta.request();
      const tipo = solicitud.resourceType();
      const publica = limpiar(solicitud.url());
      const wordpress = publica && /^https:\/\/www\.espe\.edu\.ec\/wp-(content|includes)\//.test(publica);
      const widget = publica && /^https:\/\/chatbot\.espe\.edu\.ec\/widget\.css(?:\?|$)/.test(publica);
      const permitir = solicitud.method() === 'GET' && (
        tipo === 'document' && solicitud.url() === url ||
        wordpress && (tipo === 'script' || tipo === 'stylesheet') ||
        widget && tipo === 'stylesheet'
      );
      if (publica && clases.has(tipo) && !recursos.has(publica)) {
        recursos.set(publica, {
          url: publica, kind: tipo, status: permitir ? 'detectado' : 'inventariado sin transferir',
        });
      }
      if (permitir) await ruta.continue();
      else await ruta.abort();
    });
    portada.on('response', (respuesta) => {
      const recurso = recursos.get(limpiar(respuesta.url()));
      if (recurso) {
        recurso.status = 'HTTP ' + respuesta.status();
        const longitud = respuesta.headers()['content-length'];
        if (longitud && /^\d+$/.test(longitud)) recurso.bytes = Number(longitud);
      }
    });
    portada.on('requestfailed', (solicitud) => {
      const recurso = recursos.get(limpiar(solicitud.url()));
      if (recurso?.status === 'detectado') recurso.status = 'fallo de red en el navegador';
    });
    const respuesta = await portada.goto(url, { waitUntil: 'domcontentloaded', timeout: 25000 });
    if (!respuesta?.ok()) throw new Error('La portada no respondió correctamente');
    await portada.mouse.move(350, 350);
    await portada.mouse.wheel(0, 110);
    await portada.waitForTimeout(1100);
    await portada.evaluate(async () => {
      for (let paso = 0; paso < 15; paso++) {
        const final = document.documentElement.scrollHeight - innerHeight;
        scrollTo({ top: Math.min(paso * 790, final), behavior: 'instant' });
        await new Promise((resolver) => setTimeout(resolver, 220));
        if (scrollY >= document.documentElement.scrollHeight - innerHeight - 1) break;
      }
    });
    await portada.waitForTimeout(650);
    const inventario = {
      pagina: url, capturado_en: new Date().toISOString(),
      navegador: await portada.evaluate(() => navigator.userAgent), recursos: [...recursos.values()],
    };
    const exportador = await contexto.newPage();
    for (const [nombre, contenido] of [
      ['index-renderizado.html', await portada.content()],
      ['recursos-playwright.json', JSON.stringify(inventario, null, 2)],
    ]) {
      const descarga = exportador.waitForEvent('download', { timeout: 8000 });
      await exportador.evaluate(({ nombre, contenido }) => {
        const enlace = document.createElement('a');
        enlace.href = URL.createObjectURL(new Blob([contenido], { type: 'application/octet-stream' }));
        enlace.download = nombre;
        document.body.append(enlace);
        enlace.click();
      }, { nombre, contenido });
      await (await descarga).saveAs('original/' + nombre);
    }
    return { estado: respuesta.status(), referenciasDeRed: recursos.size };
  } finally {
    await edge.close();
  }
}
```

## Conservación y límites

- El navegador ejecutó JavaScript público de la portada. Se limitaron las transferencias de imágenes, multimedia y fuentes, además de la navegación secundaria, la analítica y las llamadas a servicios. El DOM representa esa sesión y los totales pueden variar en otra fecha o según los recursos que se activen.
- Una ruta de imagen con aspecto de `linear-gradient(...)` se registró durante la observación de red y se excluyó del recuento de URL válidas. La incidencia ya figuraba en el [análisis de la portada](ANALISIS.md).
- El script conserva los enlaces originales de HTML y CSS. La copia sirve para analizar el código, con referencias a recursos que permanecen en el servidor. Una ejecución nueva puede dejar CSS de una captura anterior en disco. Las estadísticas cuentan solo los archivos obtenidos en la ejecución correspondiente.
- Los inventarios conservan los identificadores de versión estáticos admitidos y omiten credenciales, fragmentos y parámetros de sesión. La copia descargada y los inventarios se quedan en `original/`, excluido por `.gitignore`. El script y la documentación pueden versionarse.

