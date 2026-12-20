# Análisis preliminar de la portada de la ESPE

## Alcance y método

Inspección del **20 de diciembre de 2026** con Playwright MCP y Microsoft Edge 159 en modo sin ventana. La portada respondió con HTTP 200. Se recorrió de arriba abajo a 1920 × 1080 píxeles CSS, con pausas para observar contenido y animaciones al desplazarse. Se revisaron otros tres tamaños mediante ajustes del área visible. Las mediciones son aproximadas y corresponden a la sesión observada. El inventario se obtuvo del DOM de la portada, sin abrir los destinos enlazados. [Portada pública de la ESPE](https://www.espe.edu.ec/)

## Secciones observadas en orden

| Orden | Inicio aproximado a 1920 × 1080 | Sección y contenido |
|---:|---:|---|
| 1 | 0 px | Encabezado con franja de accesos institucionales, Postula Ahora, redes, ODS e idiomas. Debajo, logotipo, siete grupos de navegación y lupa. |
| 2 | 71 px | Carrusel de Matriz Sangolquí, Latacunga y Santo Domingo. Cada diapositiva tiene un video de fondo, un enlace a la sede y otro al tour virtual. |
| 3 | 651 px | Presentación institucional y buscador de carreras con cuatro selectores y botón Buscar. |
| 4 | 955 px | Investigación e Innovación, con tarjetas para el portal, los grupos y los proyectos. |
| 5 | 1 559 px | Oferta académica con accesos a grado, posgrado, doctorados, formación dual, educación continua e idiomas. Le siguen dos bandas de imágenes inclinadas y una miniatura de video. |
| 6 | 2 390 px | Historias de éxito Alumni ESPE, con cuatro perfiles en abanico sobre fondo verde. |
| 7 | 3 052 px | Noticias, con tres tarjetas de imagen, etiqueta, titular y fecha, más un enlace a todas las noticias. |
| 8 | 3 608 px | Eventos, con un campo de búsqueda y filtros de tipo y sede. Un evento destacado y dos próximos eventos. |
| 9 | 4 348 px | Certificaciones y acreditaciones, con texto introductorio y banda animada de logotipos. |
| 10 | 4 645 px | Cifras institucionales. Los contadores terminaron en 47, 33 K+, 100+ y Top 5. |
| 11 | 4 780 px | Pie con logotipo, recursos, sedes, oferta, enlaces externos, avisos legales y redes. El documento terminó cerca de 5 069 px. |

Los elementos superpuestos observados fueron el aviso de consentimiento, el acceso de accesibilidad a la izquierda, el chat a la derecha y el acceso flotante de atención, quejas y denuncias.

## Interacciones observadas y estimaciones de implementación

La segunda columna registra lo observado. Las dos últimas son **estimaciones** de esfuerzo y propuestas de implementación.

| Componente | Observación comprobada | Avanzado | Académico |
|---|---|---|---|
| Megamenú y panel móvil | «La Universidad» abrió un panel al pasar el puntero. El botón móvil abrió un panel lateral con siete grupos. | Alta. JavaScript para niveles, pestañas, foco y cierre. | Media. Listas anidadas y desplegables HTML con `details`. |
| Carrusel de sedes | La flecha avanzó de Sangolquí a Latacunga. Se observaron barra de progreso y tres videos silenciados en bucle. | Alta. JavaScript para sincronizar navegación, progreso y reproducción. | Media. Secuencia de tarjetas enlazadas con imagen o video HTML. |
| Buscador general | Se identificaron la lupa, un campo en el panel móvil y el formulario GET a `/resultados/`. El flujo de resultados quedó sin verificar. | Media. JavaScript para panel y foco. Los resultados institucionales dependen del servicio de destino. | Baja. Formulario GET nativo o enlace al buscador público. |
| Buscador de carreras | Se observaron cuatro selectores de nivel, tipo, modalidad y campus, con formulario GET hacia `/hub-carreras/`. | Media. Formulario nativo, con JavaScript si se filtran datos locales en la misma vista. | Baja. Selectores HTML y envío al destino público o enlaces a fichas. |
| Tarjetas, botones y enlaces | Se observaron en la navegación, investigación, noticias, eventos, oferta y pie. | Baja. HTML y CSS para composición y estados visuales. | Baja. HTML y CSS para cajas, imágenes y enlaces. |
| Galerías de oferta y acreditaciones | Se observaron dos bandas multimedia, una miniatura de video y una banda animada de acreditaciones. | Media a alta. CSS para el movimiento visual y JavaScript para navegación, pausa coordinada o apertura de medios. | Media. Galería estática adaptable o animación CSS sencilla. |
| Perfiles Alumni | Se observaron cuatro tarjetas en abanico en escritorio. | Media. CSS para la distribución y JavaScript si se incorpora selección interactiva. | Baja a media. Cuadrícula de testimonios. |
| Eventos | El campo aceptó texto. Las consultas de prueba no cambiaron las tarjetas visibles y ambas flechas estaban deshabilitadas con la selección mostrada. | Media a alta. JavaScript para filtros locales, estado vacío y navegación cuando haya más tarjetas. | Baja. Evento destacado y lista estática. |
| Contadores | Aumentaron en pantalla al entrar en la sección. | Media. JavaScript para detectar visibilidad y actualizar valores. | Baja. Cifras finales en HTML. |
| Consentimiento, accesibilidad y chat | Se observaron los controles del aviso y se abrió el panel de accesibilidad y el chat. | Alta. JavaScript para estados y preferencias. Un chat real requiere un servicio fuera del alcance. | Baja para accesos estáticos y controles HTML nativos. |

## Tecnologías frontend y recursos observados

| Elemento | Evidencia |
|---|---|
| CMS, tema y extensiones | WordPress, tema UiCore Pro, Elementor 4.4.3, widgets de Premium Addons, WPML 5.4.2, rutas de LiteSpeed y aviso de Complianz. |
| CSS y bibliotecas JavaScript | Flexbox en los contenedores inspeccionados. El muestreo no confirmó un framework CSS general. Se comprobó jQuery 3.7.1, GSAP 3.14.2, Slick en el carrusel de sedes y los scripts de Elementor. |
| Tipografía | `Helvetica` y `Helvetica, sans-serif` en estilos calculados. Texto base de 16 px. |
| Iconos | Se cargaron Font Awesome 5 Free, Remix Icon, Lucide, Themify e Iconic Icons. También se observaron SVG en la interfaz. |
| Recursos multimedia | Videos de fondo MP4 y WebM, fotografías, fuentes de iconos y el widget público de chat. |

## Diseño y medidas observadas

| Elemento | Observación |
|---|---|
| Paleta | Verde principal `#00723D`, blanco `#FFFFFF`, fondo claro `#FBFBFB`, gris de texto `#4D4D4D`, fondo de cifras `#070707` y verdes secundarios `#2DAD63` y `#006739`. |
| Contenedores | Franja y carrusel a ancho completo. Presentación e investigación midieron hasta 1 170 px de ancho interior en escritorio, 692 px a 768 y 333 px a 390. |
| Encabezados | Título institucional y títulos de sede de 48 px en escritorio. Los títulos de sede bajaron a 34 px en tableta y a 26 px en móvil. Investigación, oferta y acreditaciones usaron 28 px donde se mostraron. Noticias usó 22 px, Eventos 20 px y los rótulos del pie 17 px en escritorio. |
| Espaciado | Franja superior de 51 px y encabezado total de 171 px en escritorio. Se observaron separaciones de 20 px en varios bloques y 50 px de relleno vertical en Noticias. Al reducir el ancho, Noticias usó 20 px de relleno lateral. |

### Comportamiento responsive

| Resolución | Observación |
|---|---|
| 1920 × 1080 | Menú horizontal completo, carrusel a todo el ancho, buscador de carreras en una fila, noticias en tres columnas y cuatro grupos de enlaces en el pie. |
| 1366 × 768 | Menú horizontal y contenedor central de 1 170 px. Algunos accesos superiores pasan a dos líneas. El buscador de carreras queda bajo el primer pantallazo. |
| 768 × 1024 | Se conserva la franja superior y se activa el menú de hamburguesa. Los cuatro selectores de carreras siguen en fila. Noticias y Eventos ganan altura y las columnas del pie se estrechan. |
| 390 × 844 | Logotipo y disparador del panel lateral. Los selectores se apilan y las noticias quedan en una columna de tarjetas de unos 350 px. Alumni, acreditaciones y los cuatro grupos de enlaces del pie se ocultan. Permanecen las cifras, los avisos legales y las redes. |

### Incidencias observadas

- El ancho de desplazamiento del documento superó el ancho visible entre 19 y 92 px según la resolución. La causa concreta del desbordamiento no se aisló.
- El aviso inicial de consentimiento ocupó unos 435 px de alto a 390 × 844, aproximadamente la mitad de la pantalla.
- Una solicitud de imagen cuya ruta contenía `linear-gradient(...)` devolvió HTTP 404. El resto del recorrido pudo completarse.

## Inventario de enlaces

El [inventario de enlaces](inventario-enlaces-espe.csv) contiene 190 filas de datos. Se deduplicó por URL resuelta conservando las variantes con barra final o parámetros distintos. Se incluyeron los enlaces presentes en paneles de menú y del consentimiento, y se excluyó el marcador `#` sin destino. Los parámetros de sesión se omitieron de las dos URL del autenticador, que se registraron como variantes por separado.

| Categoría | Cantidad | Criterio o ejemplo |
|---|---:|---|
| Páginas del mismo dominio | 124 | Admisión, carreras, eventos y políticas. Incluye fragmentos de otras páginas del dominio. |
| Subdominios institucionales | 18 | Posgrados, revistas, directorio y tour virtual. |
| Sitios externos | 14 | Redes, Google Drive, Defensoría del Pueblo y ESPE Innovativa. |
| Documentos descargables directos | 0 | Sin enlaces detectados con atributo `download` o extensión documental. |
| Autenticación | 3 | Mi ESPE y dos variantes de URL del autenticador institucional. |
| Anclas de la portada | 31 | Treinta con ID presente en el DOM y el salto `#content`, cuyo destino no se encontró. |
| **Total** | **190** | Destinos de la portada en la sesión revisada. |

## Arquitectura y orden propuestos

Mantener el original y los dos clones en directorios independientes. Usar HTML semántico y estilos propios por clon, componentes nativos en el académico y JavaScript nativo por bloque en el avanzado. Para filtros funcionales en el avanzado se puede trabajar con datos locales, dentro del alcance sin backend.

Primero, acordar la estructura, los enlaces y los criterios de prueba. Segundo, construir el esqueleto adaptable y los componentes estáticos de ambas versiones. Tercero, integrar los menús, el carrusel, los filtros y los contadores del avanzado. Al final, comparar los resultados en las cuatro resoluciones con la [plantilla de comparación](COMPARACION.md). El reparto por bloque está en [TAREAS.md](TAREAS.md).
