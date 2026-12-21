# Comparación técnica de las tres versiones

La comparación se limita a la portada pública de la ESPE, desde el encabezado hasta el pie, incluidos los accesos flotantes. El portal original es la referencia. Los clones son dos implementaciones independientes en HTML5 y CSS3. Los enlaces que salen de la portada conducen a páginas o servicios externos al proyecto. [Análisis preliminar](ANALISIS.md) · [Acuerdo tecnológico](CONOCIMIENTOS.md)

## Tamaño y estructura

| Métrica | Portal original | Clon avanzado con IA | Clon académico | Método |
|---|---:|---:|---:|---|
| Archivos de código local medidos | 3 | 4 | 4 | Un HTML por versión y 2, 3 y 3 hojas CSS, respectivamente. |
| Líneas físicas de HTML | 3 267 | 1 421 | 912 | Conteo del HTML fuente en disco, incluidas líneas en blanco. |
| Tamaño del HTML en bytes | 916 796 | 90 356 | 56 175 | Tamaño en bytes, con los saltos de línea del archivo local. |
| Líneas físicas de CSS externo | 34 | 3 630 | 2 207 | Suma de las hojas locales. Las del original incluyen código minificado. |
| Tamaño del CSS externo en bytes | 2 844 407 | 78 674 | 41 542 | El CSS en línea del original permanece dentro del tamaño de su HTML. |
| Tamaño del código local en bytes | **3 761 203** | **169 030** | **97 717** | Suma de HTML y CSS externo. Se excluyen copias renderizadas, activos y archivos de análisis. |
| JavaScript | 113 líneas físicas del HTML con código JavaScript ejecutable en línea. Se identificaron 57 URL de JavaScript en el inventario, cuyas líneas externas no se midieron. | 0 líneas y 0 archivos | 0 líneas y 0 archivos | El recuento en línea cuenta cada línea una vez en los bloques `script` ejecutables reconocidos. Excluye JSON, declaraciones vacías y tipos de script diferido que no se identifican como JavaScript ejecutable estándar. |
| Elementos en el HTML fuente | 6 199 | 1 245 | 862 | Conteo estático de etiquetas de apertura. Incluye elementos de plantillas en el original. |
| Estructura semántica en fuente | 1 `main`, 8 `nav`, 64 `section`, 11 `article` y 1 `footer` | 1 `main`, 6 `nav`, 14 `section`, 16 `article` y 1 `footer` | 1 `main`, 5 `nav`, 42 `section`, 16 `article` y 1 `footer` | Conteo por etiqueta. En el académico muchas secciones corresponden a grupos de enlaces del menú. |
| Elementos del DOM observado | 6 809 en la copia serializada | 1 245 en Edge | 862 en Edge | El original corresponde a la captura histórica. Los clones se abrieron en archivos locales y se contaron con `document.querySelectorAll('*').length`. |

La referencia original conserva dos objetos distintos. **El HTML servido** se guardó con dos hojas CSS de LiteSpeed y Complianz. **El DOM serializado** es una captura posterior de 956 860 bytes y 2 942 líneas, guardada en `original/index-renderizado.html`. Los 425 destinos del inventario original combinan HTML, DOM, CSS y red. De ellos se descargaron 3 en esa fase y se dejaron 422 inventariados. Los conteos de DOM sirven para describir la estructura de cada captura. Las condiciones de la sesión histórica y de las aperturas locales limitan su uso como medida de rendimiento. [Copia local e inventario del original](ORIGINAL.md)

### Recursos multimedia y compartidos

| Tipo | Portal original, URL identificadas | Clon avanzado, archivos referenciados | Clon académico, archivos referenciados | Archivos compartidos por los clones |
|---|---:|---:|---:|---:|
| Imágenes e iconos | 330 | 72 | 45 | 45 |
| Fuentes | 32 | 2 | 2 | 2 |
| Multimedia | 3 | 3 videos | 0 archivos multimedia locales | 0 |
| Total de esas categorías | 365 URL | 77 archivos | 47 archivos | 47 archivos |
| Tamaño local de los recursos referenciados | Sin total comparable. Se identificaron URL y la selección local se descargó por separado. | 13 304 952 bytes | 9 514 545 bytes | 9 514 545 bytes |

Los dos clones referencian en conjunto **77 archivos únicos y 13 304 952 bytes**. Los 47 archivos del académico están incluidos en esa unión. Los 30 exclusivos del avanzado son 27 imágenes y los tres videos del carrusel. La galería académica conserva el enlace externo al video institucional de YouTube. La selección descargada en el equipo tiene 80 archivos y 13 560 820 bytes contando los tres videos. Los tres archivos que la unión deja fuera son fuentes de iconos. Estas cifras son tamaños en disco de archivos referenciados o disponibles. La carga diferida y la selección de medios según la vista o la preferencia de movimiento pueden cambiar los recursos solicitados al abrir la portada. [Selección y condiciones de uso](RECURSOS.md)

### Procedimiento de medición

La medición de fuentes se hizo el **21 de diciembre de 2026** sobre `feature/martin` en `50cc695`, con Python 3.13 en Windows. El código original corresponde a las descargas y la captura del 20 de diciembre. Se contaron líneas con `bytes.splitlines()`, tamaño con `len(read_bytes())` y etiquetas con `HTMLParser`. Las hojas originales se seleccionaron de las filas de CSS descargado en `original/inventario-recursos.csv`. En cada clon se midieron `index.html` y las tres hojas de `css/`. Los recursos se obtuvieron de rutas hacia `assets/` en el HTML y las expresiones `url()` del CSS. Se resolvieron respecto al archivo que las declara y se deduplicaron por ruta, dentro de cada clon y en la unión.

La evidencia local `.playwright-mcp/fase-6d/` conserva `medir_fuentes.py`, `mediciones-fuente.json` y la comprobación de apertura en Edge 159 a 1366 × 768. Cuando la evidencia local esté disponible, el cálculo se puede repetir desde la raíz del repositorio con el siguiente comando de PowerShell.

```powershell
python .\.playwright-mcp\fase-6d\medir_fuentes.py --guardar .\.playwright-mcp\fase-6d\mediciones-fuente.json
```

## Diseño y comportamiento

| Criterio | Portal original | Clon avanzado con IA | Clon académico |
|---|---|---|---|
| Tecnologías | WordPress, UiCore Pro, Elementor, Premium Addons, WPML y Complianz. En la sesión se observaron jQuery, GSAP, Slick y scripts de Elementor. | HTML5 y CSS3. La IA apoyó el desarrollo. La portada servida carece de JavaScript y de servicios de IA propios. | HTML5 y CSS3 conforme al temario. Usa selectores de clase, ID y descendencia, pseudoclases, Flexbox, Grid y media queries. |
| Distribución y posicionamiento | Contenedores Flexbox en el material inspeccionado, franja y carrusel a ancho completo y un contenedor de contenido de hasta 1170 px. El encabezado se superpone al carrusel y hay accesos sobre la página. | Flexbox, Grid, propiedades lógicas, posición absoluta para fichas y navegación, y superposición controlada con `z-index`. Las bandas usan recorte y unidades de consulta de contenedor. | Flexbox y Grid con media queries. Las sedes ocupan una misma celda de Grid durante el ciclo y se apilan en la vista de lista. El carrusel principal sigue al encabezado. Las galerías usan cuadrículas y `background-size: cover`. |
| Fidelidad visual | Referencia de paleta, orden, jerarquía y elementos observados. | Conserva videos en escritorio y tableta, tarjetas sobre el carrusel, bandas animadas y contadores progresivos cuando el navegador admite la técnica. | Conserva identidad, orden y contenidos principales. Las imágenes fijas, las cuadrículas y los controles en flujo cambian el ritmo visual. |
| Navegación | Megamenú por puntero, panel lateral móvil y buscador general. Se observaron siete grupos. | `details` y `summary` para divulgación, CSS para presentación de paneles y enlace al buscador general institucional. | Siete desplegables nativos y apertura móvil mediante `:target`, con cierre explícito dentro de la página. |
| Interactividad y controles | JavaScript coordina el carrusel, las galerías y otras funciones observadas. Los formularios de carreras envían los filtros al catálogo. | Radios y casillas con `:has()` para seleccionar o pausar sedes, detener bandas y reflejar el estado de filtros de eventos en la muestra local. `popover` abre paneles de ayuda nativos. | `@keyframes` para la secuencia de sedes y anclas para pausar, reanudar o listar las tres sedes. Galerías y acreditaciones estáticas. Paneles de ayuda con `:target` y `details`. |
| Accesibilidad | Se observaron un panel de accesibilidad y aviso de consentimiento. La inspección histórica registró un destino faltante para el salto `#content`. | Se probó navegación con teclado, foco visible, pausa, retorno al desplazamiento de galerías después de Tab y reducción de movimiento. El ajuste local muestra una imagen fija; el medio oculto puede seguir reproduciéndose internamente. | Se probó foco visible, funcionamiento de menús con teclado y tacto y preferencia de movimiento reducido. La vista de sedes apiladas ofrece un acceso directo sin animación. |
| Rendimiento | El inventario da una aproximación del alcance de las dependencias observadas. | El tamaño local es mayor que el del académico y los videos son parte de la diferencia. La solicitud de video depende de las condiciones de presentación. | La colección de archivos referenciados es menor y carece de video local. |
| Complejidad y mantenibilidad | El CSS empaquetado y los componentes del CMS dificultan atribuir una medición a un widget. La captura describe lo servido, que cambia con el portal. | 3 630 líneas CSS, 44 `details` y dependencias entre controles y selectores relacionales. Interacciones más cercanas al original y mayor necesidad de probar estados y compatibilidad. | 2 207 líneas CSS y 14 `details`. Las cuadrículas estáticas y el uso de anclas simplifican el seguimiento del código, a cambio de una representación más limitada de los estados originales. |

No se compararon tiempos de carga, bytes transferidos ni métricas de experiencia de usuario. La captura original restringió algunas solicitudes y las validaciones de los clones usaron archivos locales en Edge. Tampoco se calculó un porcentaje de similitud visual ni se realizó una auditoría integral de conformidad con accesibilidad. [Tecnologías observadas](ANALISIS.md#tecnologías-frontend-y-recursos-observados) · [Descripción de la captura](ORIGINAL.md#conservación-y-límites)

### Adaptación a las cuatro resoluciones

Los valores son coordenadas Y del inicio del buscador en píxeles CSS, redondeadas al píxel. La columna original procede de la referencia histórica reutilizada en 6A. Las columnas de los clones corresponden a la validación de 6C tras los ajustes de 6B.

| Resolución | Original | Avanzado | Académico | Diferencia observable |
|---|---:|---:|---:|---|
| 1920 × 1080 | 651 | 658 | 642 | Menú principal en escritorio en las tres versiones. Después de 6B, los clones quedaron a 7 y 9 px de la posición observada del buscador. |
| 1366 × 768 | 624 | 634 | 631 | Las dos acciones de sede caben en una fila en el avanzado tras el ajuste de 6B. |
| 768 × 1024 | 770 | 725 | 761 | La navegación se abre con un control móvil. El académico conserva los cuatro selectores en una fila de Grid. |
| 390 × 844 | 633 | 603 | 620 | Los selectores se apilan. Los clones conservan el acceso móvil al menú y adaptan las secciones inferiores. |

El original mostró excesos de ancho horizontal de **92, 65, 37 y 19 px**, respectivamente, en las capturas locales. En 6C los clones presentaron `scrollWidth` igual al ancho útil en las ocho combinaciones de portada y resolución. El ancho útil puede ser menor que la resolución nominal por la barra vertical. Las comparaciones completas de 6A registran la referencia original junto a los clones previos a los ajustes. Las de 6B documentan los cambios dirigidos y las capturas finales de 6C verifican el estado posterior. La evidencia local está en `.playwright-mcp/fase-6a/`, `fase-6b/` y `fase-6c/`, con este último directorio como referencia para el código final. [Capturas del original](RECURSOS.md#capturas-de-referencia)

### Soluciones sin JavaScript y diferencias funcionales

- **Carrusel.** El original observado cambia de sede cada seis segundos y coordina video, indicadores y navegación. El avanzado infiere el estado de radios y casillas y reutiliza la imagen de la sede con la pausa o la preferencia de movimiento reducido. El académico anima el turno de imágenes y ofrece pausa y lista de sedes. [CSS avanzado de la portada](../clon-ia/css/superior.css) · [CSS académico de la portada](../clon-academico/css/superior.css)
- **Galerías, eventos y contadores.** El avanzado usa `:has()` para cambiar de estado en galerías y acreditaciones, filtra la muestra local de eventos con el estado de los selectores y usa `@property` y `animation-timeline` para los contadores, con cifras finales disponibles como respaldo. El académico usa cuadrículas, una lista de eventos visible y cifras escritas en HTML. Los dos formularios de eventos entregan al portal institucional la búsqueda de texto, tipo y sede. La muestra local se actualiza en el HTML. [CSS inferior avanzado](../clon-ia/css/inferior.css) · [CSS inferior académico](../clon-academico/css/inferior.css)
- **Paneles y servicios.** En el avanzado los botones con `popovertarget` abren paneles nativos. El académico los abre con fragmentos y utiliza divulgaciones nativas para el contenido. El consentimiento es demostrativo, sin almacenamiento real. El asistente presenta orientación y enlaces, sin chat en tiempo real. Los enlaces institucionales abren los servicios públicos correspondientes. [HTML avanzado](../clon-ia/index.html) · [HTML académico](../clon-academico/index.html)

### Enlaces y formularios

El inventario original de 190 destinos corresponde a la portada observada y aplica un criterio de deduplicación distinto al de la revisión final. En 6C se contaron **225 enlaces en el avanzado y 198 en el académico**. El inventario vigente contiene **241 filas deduplicadas** que incluyen enlaces, formularios y recursos. Los **144 destinos externos únicos** del conjunto incluyen los 143 del académico. El acceso al buscador general institucional es exclusivo del avanzado.

Se contrastaron documentalmente los destinos con la referencia y las sustituciones acordadas. El muestreo HTTP abarcó 38 destinos externos activos: 32 respuestas 200 directas, 2 redirecciones con respuesta final 200, 1 confirmación de metadatos del video, 1 restricción de acceso y 2 perfiles de redes sin confirmación concluyente. Los otros 106 destinos tuvieron contraste documental sin consulta HTTP. En 6C se interceptaron los envíos GET de Carreras y Eventos en Edge para verificar el método y los parámetros de los dos clones. Estas pruebas comprueban lo que envía la portada. El portal de destino procesa los resultados. Los datos vigentes se conservan localmente en `.playwright-mcp/fase-6c/inventario-enlaces.csv` y `VALIDACION-FINAL.md`. [Inventario original](inventario-enlaces-espe.csv)

| Fase y uso | Ruta original que devolvió HTTP 404 | Sustitución institucional verificada |
|---|---|---|
| 6B · Posgrados | `www.espe.edu.ec/programas-posgrados/` | [Centro de Posgrados](https://posgrados.espe.edu.ec/) |
| 6B · Portal de idiomas | `test-cec.espe.edu.ec/oferta-academica-cec/#espe-cec-dept-0` | [Oferta del CEC filtrada por idiomas](https://www.espe.edu.ec/oferta-academica-cec/?espe_idiomas=1) |
| 6B · Catálogo general de Educación Continua | `test-cec.espe.edu.ec/oferta-academica-cec/` | [Oferta general del CEC](https://www.espe.edu.ec/oferta-academica-cec/) |
| 6B · Portada de Educación Continua | `test-cec.espe.edu.ec/` | [Educación Continua](https://www.espe.edu.ec/home-educacion-continua/) |
| 6B · Capacitación Corporativa | `test-cec.espe.edu.ec/capacitacion-corporativa/` | [Capacitación Corporativa](https://www.espe.edu.ec/capacitacion-corporativa/) |
| 6B · Oxford Test | `test-cec.espe.edu.ec/oxford-test/` | [Oxford Test](https://www.espe.edu.ec/oxford-test/) |
| 6C · Transferencia de Tecnología, menú móvil avanzado | `www.espe.edu.ec/transferencia-de-tecnologia/` | [Transferencia Tecnológica](https://www.espe.edu.ec/transferencia-tecnologica/) |
| Después de 6C · Convocatorias de Servicios Comunitarios, menú avanzado | `www.espe.edu.ec/convocatorias-servicios-comunitarios/` | [Convocatorias de Vinculación](https://www.espe.edu.ec/convocatorias-vinculacion/). Su sección Proyectos Sociales incluye desarrollo comunitario, bases e instrucciones de registro. |

## Balance y conclusiones

| Aspecto | Portal original | Clon avanzado con IA | Clon académico |
|---|---|---|---|
| Ventajas | Integra la portada con servicios públicos y contenido dinámico, y ofrece la referencia de identidad, navegación y presentación. | Se aproxima al comportamiento observado con controles nativos, video, transiciones y animaciones CSS. Las capas del proyecto se pueden revisar por archivo y componente. | Su menor tamaño de código y su uso de patrones del curso facilitan seguir la relación entre estructura, estilo y estado visible. Los contenidos principales permanecen accesibles con representaciones estáticas. |
| Limitaciones | El inventario y el DOM dependen de la sesión. El CSS minificado y las dependencias del CMS dificultan aislar cambios. La captura registró desbordamiento horizontal. | Los selectores relacionales y las animaciones ligadas al desplazamiento requieren probar compatibilidad, foco y estados combinados. Los paneles y filtros locales tienen un alcance acotado. | Las cuadrículas y cifras fijas simplifican las bandas animadas y los contadores. Las anclas dejan el estado de navegación en el fragmento de URL y algunos controles funcionan como representaciones. |
| Aprendizaje | Separar la respuesta servida, el DOM ejecutado y la red evita atribuir al HTML comportamientos que surgen después. | Los controles HTML y CSS resuelven varias interacciones observadas, con una relación directa entre mayor fidelidad funcional y más estados que revisar. | Mantener el alcance de la portada permite priorizar HTML semántico, navegación y acceso al contenido cuando la interacción original requiere más lógica. |

La comparación encontró **169 030 bytes de código local en el avanzado frente a 97 717 en el académico** y **47 archivos gráficos o tipográficos compartidos**. La separación entre código y medios permitió identificar que la diferencia de peso local también responde al video y a las imágenes adicionales. Las pruebas en Edge sostienen la comparación de navegación, foco y adaptación a las cuatro vistas. La revisión conjunta y la aprobación del Pull Request definitivo siguen pendientes. [Seguimiento del proyecto](TAREAS.md)
