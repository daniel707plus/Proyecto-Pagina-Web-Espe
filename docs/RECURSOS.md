# Recursos gráficos de la portada

Selección del **20 de diciembre de 2026**, preparada con el inventario de la fase 3A, el HTML y CSS ya guardados y una comprobación en Microsoft Edge con Playwright MCP. Todas las URL del manifiesto corresponden a archivos públicos del dominio institucional. [Portada de la ESPE](https://www.espe.edu.ec/)

## Reproducir la descarga

Con los archivos de esta fase disponibles en el repositorio, abre una terminal en su raíz y usa Python 3.10 o posterior:

```sh
python scripts/descargar_recursos.py
```

El comando usa la biblioteca estándar y requiere Internet para obtener los archivos que falten. No necesita ejecutar el descargador de HTML y CSS. El [manifiesto](../scripts/recursos-portada.csv) fija el nombre y la URL de cada recurso. El script consulta `robots.txt` antes de descargar, realiza solicitudes en serie, limita el tamaño y el tiempo de espera, y vuelve a intentar una vez en caso de errores transitorios. Verifica el tipo HTTP y la estructura del archivo, compara el contenido por SHA-256 y reutiliza los archivos locales válidos. El registro local `original/descarga-recursos.json` conserva las rutas efectivas, dimensiones, huellas y errores.

Abre `original/catalogo-recursos.html` directamente en el navegador. Sus tarjetas cargan las miniaturas desde los archivos locales y muestran peso, formato y dimensiones cuando están disponibles. Las fuentes aparecen como fichas. Copia la ruta indicada desde el `index.html` de cualquiera de los clones. Desde una hoja en `css/` se necesita un nivel adicional de `../`.

## Organización y correspondencia

Los nombres locales usan minúsculas, guiones y la extensión de origen. Las imágenes se agrupan en `assets/imagenes/terceros-local/<seccion>/`. Los iconos independientes se guardan en `assets/iconos/terceros-local/` y las fuentes de iconos en `assets/fuentes/terceros-local/`.

| Sección | Archivos de referencia | Archivos | Bytes |
|---|---|---:|---:|
| Encabezado | `encabezado/logotipo-institucional.png`. Banderas y favicon en la carpeta de iconos. | 4 | 13 809 |
| Menús y sedes | `menus/` contiene las miniaturas de las pestañas. La segunda imagen de Educación Continua se comparte con el fondo de `footer/`. Las imágenes principales de las sedes se guardan en `carrusel/`. | 26 | 857 457 |
| Carrusel | `carrusel/matriz-sangolqui.webp`, `sede-latacunga.webp` y `sede-santo-domingo.webp`. | 3 | 312 008 |
| Investigación e Innovación | `investigacion/edificio-investigacion.jpg`, `clase-geoespacial.webp` y `estudiantes-biotecnologia.jpg`. | 3 | 916 972 |
| Oferta académica y galerías | Las fotos de las dos bandas están en `oferta/`. | 12 | 5 015 124 |
| Alumni | Cuatro retratos en `alumni/`. | 4 | 237 486 |
| Noticias | Tres portadas en `noticias/`. | 3 | 352 300 |
| Eventos | `eventos/novena-navidena.jpg` y `eventos/patron-de-fondo.png`. | 2 | 388 830 |
| Acreditaciones | Trece logotipos en `acreditaciones/`. | 13 | 1 796 573 |
| Pie | `footer/logotipo-blanco.webp` y `footer/fondo-educacion-continua.jpg`. | 2 | 293 780 |
| Iconografía | Font Awesome Solid, Remix Icon, Lucide, Iconic Icons y Themify en la carpeta de fuentes. | 5 | 510 876 |
| **Total** | | **77** | **10 695 215** |

Se prefirieron miniaturas de aproximadamente 300 px para los paneles del menú, 768 px para dos tarjetas de investigación y 1 024 px para las portadas de noticias. Se conservaron las variantes de mayor tamaño que el portal usa en las galerías cuando el inventario no ofrecía una dimensión alternativa adecuada. Los contadores y los accesos flotantes se pueden documentar con el tratamiento de texto, CSS e iconografía de la portada. No se seleccionaron fondos rasterizados específicos para esos controles. Helvetica se observó como familia del sistema y se conservó como referencia tipográfica.

## Procedencia y condiciones de uso

- El manifiesto, el descargador y esta documentación son archivos propios que pueden versionarse. El manifiesto publica únicamente metadatos y URL públicas.
- El portal sirve los logotipos, las fotografías, los retratos, los fondos y las marcas de acreditación. La autorización de redistribución de estos archivos, las banderas y las capturas no se pudo verificar. Quedan para referencia local en rutas ignoradas por Git.
- Las distribuciones oficiales de Font Awesome Free 5 y Lucide documentan SIL OFL 1.1 para fuentes de Font Awesome e ISC para Lucide, con avisos adicionales para el material derivado de Feather. El proyecto Remix Icon documenta su licencia actual y el cambio de 2026. Esas referencias no permiten confirmar la versión exacta de todos los binarios instalados en UiCore. [Font Awesome Free 5](https://github.com/FortAwesome/Font-Awesome/blob/5.15.4/LICENSE.txt) · [Lucide](https://lucide.dev/license) · [Remix Icon](https://github.com/Remix-Design/RemixIcon/blob/master/License)
- Themify publica una distribución de su iconografía. No se verificaron la licencia del archivo servido por UiCore ni la de Iconic Icons. Las cinco fuentes descargadas se mantienen locales. [Themify Icons](https://themify.me/themify-icons)

## Capturas de referencia

Las cuatro capturas son JPEG de página completa en `original/capturas/`. La resolución nominal es el área visible usada al diseñar la página. El JPEG también conserva el desbordamiento horizontal del documento observado en ese tamaño.

| Área visible | Archivo | Dimensiones del JPEG |
|---|---|---|
| 1920 × 1080 | `portada-1920x1080.jpg` | 2012 × 5068 |
| 1366 × 768 | `portada-1366x768.jpg` | 1431 × 5042 |
| 768 × 1024 | `portada-768x1024.jpg` | 805 × 6341 |
| 390 × 844 | `portada-390x844.jpg` | 409 × 7022 |

Se recorrió verticalmente la página antes de cada captura, con pausas para la carga diferida. Se usó Matriz Sangolquí como diapositiva inicial y se pausó el avance automático del carrusel. El aviso de consentimiento se descartó en el contexto de pruebas. El fotograma del video, el desplazamiento de las galerías y el contenido de noticias y eventos pueden variar. Los servicios externos y llamadas de analítica quedaron fuera de la sesión. `original/capturas/observaciones.json` guarda el área visible, el punto alcanzado al desplazarse y el resumen de recursos observados.

## Verificación y pendientes

- La primera ejecución obtuvo **77 archivos únicos**, **10 695 215 bytes**, **0 duplicados de contenido descartados** y **0 descargas fallidas**, en **16,69 s**. Quedaron fuera las variantes alternativas y los recursos ajenos al alcance.
- La segunda ejecución validó y reutilizó **77 archivos** en **0,57 s**, con **0 descargas**. Edge abrió el catálogo local, decodificó las **72 miniaturas** y cargó las **cinco fuentes**. Se comprobaron las cuatro capturas y las reglas de exclusión con `git check-ignore`.
- En la fase 3B quedaron fuera los tres videos del carrusel y la miniatura externa de YouTube de una galería. Las tres imágenes estáticas de las sedes se conservan. La miniatura de YouTube sigue fuera del manifiesto.

## Videos del carrusel en la fase 4D

Los tres archivos se obtuvieron de direcciones públicas del portal, sin editarlos. Las respuestas declararon tipos `video/mp4` y `video/webm`. Edge leyó las resoluciones y duraciones indicadas en la tabla. No se verificó una licencia de redistribución y los videos se mantienen para referencia académica local.

| Sede y procedencia | Archivo local | Formato y resolución | Duración | Bytes |
|---|---|---|---:|---:|
| [Matriz Sangolquí](https://www.espe.edu.ec/wp-content/uploads/2026/06/Matriz-Banner.mp4) | `matriz-sangolqui.mp4` | MP4, 1280 × 720 | 7,07 s | 825 416 |
| [Latacunga](https://www.espe.edu.ec/wp-content/uploads/2026/05/Espe-Latacunga-Banner.webm) | `sede-latacunga.webm` | WebM, 1280 × 720 | 8,00 s | 1 188 624 |
| [Santo Domingo](https://www.espe.edu.ec/wp-content/uploads/2026/06/Santo-domingo.mp4) | `sede-santo-domingo.mp4` | MP4, 853 × 480 | 8,37 s | 851 565 |
| **Total** | | | | **2 865 605** |

Para obtener solo los videos, ejecuta desde la raíz:

```sh
python scripts/descargar_recursos.py --videos
```

El comando guarda los tres archivos en `assets/videos/terceros-local/carrusel/` y el registro de descarga en `assets/videos/terceros-local/descarga-videos.json`. Git excluye ambos. El comando habitual, sin `--videos`, conserva el alcance de los recursos gráficos. El clon usa las imágenes locales como respaldo, en teléfonos y con movimiento reducido.

### Observación del original en Edge

| Área visible | Altura del encabezado | Inicio del carrusel, desde arriba | Altura del carrusel |
|---|---:|---:|---:|
| 1920 × 1080 | 171 px | 71 px | 716 px |
| 1366 × 768 | 144 px | 44 px | 590 px |
| 768 × 1024 | 210 px | 110 px | 614 px |
| 390 × 844 | 93 px | −7 px | 614 px |

El original desplaza verticalmente una sede cada 6 s con una transición configurada de 850 ms. Tiene flecha manual de avance, una barra de progreso y videos silenciados en bucle. La tarjeta observada usa Helvetica, títulos en dos líneas de 24 y 28 px en escritorio, verde `#00723D`, fondo blanco al 57 %, desenfoque de 10 px, radio de 15 px y sombra interior clara. Las dos acciones llevan a la página pública de la sede y al mismo portal de recorridos. [Portada de la ESPE](https://www.espe.edu.ec/)
