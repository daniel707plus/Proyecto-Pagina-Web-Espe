# Tareas y responsabilidades

Cada integrante implementará su bloque en las dos portadas con HTML5 y CSS3. El [alcance de AGENTS.md](../AGENTS.md) excluye las páginas internas y mantiene los destinos institucionales verificados. La [guía de conocimientos](CONOCIMIENTOS.md) define las técnicas permitidas en cada versión.

## Reparto y delimitadores de la portada

La tabla conserva el reparto y las claves de los delimitadores usados durante el desarrollo paralelo. En la fase 6C se comprobaron y retiraron los 17 pares temporales de cada `index.html`. El bloque de encabezado contiene los accesos y las navegaciones. Los menús desplegables están dentro de la navegación principal.

| Orden | Sección | Responsable | Clave del delimitador |
|---:|---|---|---|
| 1 | Encabezado e identidad institucional | Martín | `MARTIN ENCABEZADO` |
| 1.1 | Accesos rápidos superiores | Martín | `MARTIN ACCESOS_RAPIDOS` |
| 1.2 | Barra de navegación principal | Martín | `MARTIN NAVEGACION_PRINCIPAL` |
| 1.2.1 | Menús desplegables | Martín | `MARTIN MENUS_DESPLEGABLES` |
| 1.3 | Navegación móvil | Martín | `MARTIN NAVEGACION_MOVIL` |
| 2 | Carrusel principal | Martín | `MARTIN CARRUSEL_PRINCIPAL` |
| 3 | Presentación y buscador de carreras | Martín | `MARTIN BUSCADOR_CARRERAS` |
| 4 | Investigación e innovación | Martín | `MARTIN INVESTIGACION_E_INNOVACION` |
| 5 | Oferta académica | Daniel | `DANIEL OFERTA_ACADEMICA` |
| 6 | Galerías | Daniel | `DANIEL GALERIAS` |
| 7 | Alumni | Daniel | `DANIEL ALUMNI` |
| 8 | Noticias | Daniel | `DANIEL NOTICIAS` |
| 9 | Eventos | Daniel | `DANIEL EVENTOS` |
| 10 | Acreditaciones | Daniel | `DANIEL ACREDITACIONES` |
| 11 | Contadores | Daniel | `DANIEL CONTADORES` |
| 12 | Pie de página | Daniel | `DANIEL PIE_DE_PAGINA` |
| Superpuesto | Accesos flotantes | Daniel | `DANIEL ACCESOS_FLOTANTES` |

Martín prepara los estilos generales iniciales. Los cambios posteriores en `general.css` se coordinan. Durante el trabajo paralelo se conserva el alcance de cada bloque según [AGENTS.md](../AGENTS.md). Para empezar la implementación cuando se autorice, Daniel trabaja en el interior de sus pares y en `css/inferior.css` de cada clon. Los recursos compartidos se referencian desde `../assets/` en HTML y `../../assets/` en CSS.

## Fase 1. Inspección y análisis

- [x] Martín. Inspeccionar la portada pública con Playwright y Edge en las cuatro resoluciones acordadas.
- [x] Martín. Identificar secciones, tecnologías, interacciones y medidas.
- [x] Martín. Clasificar los enlaces de la portada y preparar el inventario.

## Fase 2. Arquitectura y documentación

- [x] Martín. Verificar el directorio, la rama local, el remoto y los archivos existentes.
- [x] Martín. Preparar la arquitectura del repositorio y las exclusiones locales.
- [x] Martín. Documentar el análisis, las reglas, las tareas y la plantilla de comparación.
- [x] Martín. Trasladar el inventario a `docs/` y verificar su integridad.
- [ ] Ambos. Confirmar conjuntamente el reparto de trabajo, el alcance y los acuerdos tecnológicos. La revisión definitiva con Daniel sigue pendiente.

## Fase 3. Original y recursos compartidos

- [x] Martín. Incorporar las reglas permanentes de seguimiento y de comentarios en `AGENTS.md`.
- [x] Martín. Obtener el código público de la portada para la referencia local en `original/`.
- [x] Martín. Verificar y documentar un procedimiento reproducible, el inventario de recursos y las mediciones de la copia local. [Procedimiento y resultados](ORIGINAL.md).
- [x] Seleccionar y organizar imágenes, iconos y fuentes de uso compartido en `assets/`. Selección local verificada por Martín.
- [x] Documentar la procedencia y las condiciones de uso verificables de los recursos incorporados. [Registro de Martín](RECURSOS.md).
- [x] Martín. Verificar el descargador y el catálogo local y guardar capturas de referencia en las cuatro resoluciones.

## Fase 4. Preparación compartida y clon avanzado

### Preparación compartida (4A)

- [x] Martín. Actualizar la documentación del acuerdo HTML5 y CSS3 para ambos clones y conservar el análisis histórico.
- [x] Martín. Crear los dos esqueletos HTML y sus hojas de estilos, y documentar el reparto y los delimitadores.
- [x] Martín. Validar la estructura, la carga local en cuatro resoluciones, los recursos compartidos y la integridad de la referencia.

### Martín

- [x] Definir los estilos generales iniciales.
- [x] Implementar el encabezado institucional, los accesos rápidos y la barra de navegación. Validado con Edge a 1920 × 1080, 1366 × 768, 768 × 1024 y 390 × 844.
- [x] Implementar los siete menús desplegables y la navegación móvil con HTML y CSS. Validado en Edge en las cuatro resoluciones, con ratón, teclado y tacto según el dispositivo.
- [x] Implementar el carrusel principal de las tres sedes con HTML y CSS. Validado en Edge en las cuatro resoluciones, con ciclo automático completo, pausa, selección manual, movimiento reducido y encabezado superpuesto.
- [x] Implementar el buscador de carreras con cuatro selectores HTML nativos y envío GET al catálogo público. Validado en Edge en las cuatro resoluciones, con teclado y acceso desde el carrusel. Confirmado el envío y reconocimiento de `ucarr_tipo=grado`.
- [x] Implementar Investigación e Innovación con las tres tarjetas de la portada. Validado en Edge en las cuatro resoluciones, incluidos imágenes, destinos, teclado y continuidad del bloque superior.

### Daniel

- [x] Implementar Oferta Académica y las galerías.
  - Galerías incorpora un control HTML para detener y reanudar ambas bandas; la pausa permite desplazarlas manualmente y respeta la preferencia de movimiento reducido.
- [x] Implementar Alumni y Noticias.
- [x] Implementar Eventos y sus controles.
  - Alcance funcional del clon IA. Los filtros CSS actúan sobre los tres eventos de la muestra local, todos de tipo Encuentro y del Campus Matriz Sangolquí. Otras selecciones muestran un estado vacío con restablecimiento. La búsqueda por texto envía los parámetros GET al portal público de la ESPE, que procesa los resultados. La muestra local se actualiza manualmente en HTML. La navegación móvil usa dos enlaces a las tarjetas y admite desplazamiento horizontal nativo. En tableta y escritorio ambas tarjetas son visibles. Las animaciones respetan la preferencia de movimiento reducido.
- [x] Implementar Acreditaciones y Contadores.
  - Alcance funcional del clon IA. Acreditaciones usa una banda continua de logotipos con pausa y navegación horizontal. Los contadores presentan las cifras 47, 33K+, 100+ y Top 5 mediante animaciones CSS vinculadas al desplazamiento. El avance puede invertirse al desplazar hacia atrás y depende del soporte de las líneas temporales de vista. En navegadores sin ese soporte y con movimiento reducido se muestran las cifras finales en HTML. El fondo de los contadores aproxima mediante gradientes CSS la cuadrícula animada del Canvas original. Las cifras son estáticas y se actualizan manualmente.
  - El control de pausa de Acreditaciones se sitúa antes de la banda para conservar su posición al cambiar de estado. Al detener y reanudar las bandas de Galerías y Acreditaciones, el recorrido comienza desde el inicio y se puede navegar manualmente durante la pausa.
- [x] Implementar el pie y los accesos flotantes.
  - Alcance funcional del clon IA. El pie incorpora los 18 enlaces de referencia. Los accesos flotantes usan HTML y CSS, con aviso de consentimiento reversible en la vista actual, enlace oficial de atención, paneles nativos y ajustes visuales de accesibilidad. El espacio final de los accesos permite alcanzar los enlaces del pie al desplazarse hasta el final. La demostración de consentimiento no almacena cookies ni preferencias. Los ajustes de accesibilidad no son un sustituto del servicio especializado del portal ni incluyen lector de pantalla, diccionario o navegación por voz. El asistente muestra respuestas de orientación y enlaces oficiales sin enviar mensajes ni conectarse a servicios de IA. Los paneles requieren soporte de `popover` y los ajustes locales se restablecen al recargar.
  - Revisión de Daniel en las cuatro resoluciones: aviso con espacio adaptable, controles del pie y del formulario accesibles, foco visible, navegación móvil y controles de pausa comprobados con Playwright. Se ajustaron el contraste de etiquetas, espaciado de Alumni, encuadre de Galerías y fondos decorativos.

### Ambos

- [x] Integrar los bloques y los recursos compartidos en `feature/martin`. La incorporación definitiva a `main` queda para el Pull Request final.
- [x] Adaptar la distribución a escritorio, tableta y celular. Verificado en Edge en las cuatro resoluciones acordadas.
- [x] Probar la navegación, la interacción por teclado y los estados de cada componente. Auditoría 6A y regresiones 6B y 6C.

## Fase 5. Clon académico

### Martín

- [x] Definir los estilos generales iniciales con las técnicas acordadas.
- [x] Construir el encabezado, los accesos rápidos, la barra principal, los siete desplegables y la navegación móvil con las técnicas HTML y CSS permitidas. Verificado en Edge a 1920 × 1080, 1366 × 768, 768 × 1024 y 390 × 844. Se contrastaron los 136 enlaces con el inventario local de la portada.
  - Los desplegables nativos se activan por clic, teclado o tacto. El menú móvil se abre dentro de la página mediante un anclaje CSS y se cierra con «Cerrar menú». La apertura por puntero del original y su panel lateral se sustituyen por esos controles.
- [x] Representar el carrusel principal con las tres imágenes locales y un ciclo CSS de seis segundos por sede. Verificado en Edge a 1920 × 1080, 1366 × 768, 768 × 1024 y 390 × 844, con indicadores, pausa, reanudación y movimiento reducido. La vista en lista permite acceder directamente a las tres sedes y sustituye el avance manual entre diapositivas.
- [x] Construir el formulario de carreras y la sección de Investigación e Innovación. Verificado en las cuatro resoluciones con envío GET y los cuatro parámetros del catálogo, los destinos de las tarjetas, recursos locales, distribución adaptable y revisión de las restricciones académicas. Las capturas completas y comparaciones de la fase 5B se guardaron en `.playwright-mcp/fase-5b/`.

### Daniel

- [x] Construir la Oferta Académica y las galerías.
  - Oferta Académica construida y verificada en las cuatro resoluciones con HTML5, Flexbox, CSS externo y media queries Mobile First. Galerías presenta doce recursos gráficos locales en dos grupos estáticos adaptables mediante CSS Grid e imágenes de fondo. El desplazamiento del carrusel original se representa mediante una cuadrícula visible completa. El video se enlaza a YouTube con una imagen local de la sede.
- [x] Construir Alumni, Noticias y Eventos.
  - Alumni construido y verificado en las cuatro resoluciones con HTML5, CSS Grid, retratos locales, fondo sólido y una inclinación estática sencilla en escritorio. Noticias construida y verificada en las cuatro resoluciones con tarjetas estáticas, imágenes locales y enlaces institucionales. Eventos construido y verificado en las cuatro resoluciones con un destacado, dos próximos eventos visibles, recursos locales y un formulario HTML que envía texto, tipo y sede mediante GET al portal institucional. Playwright verificó la solicitud mediante una respuesta simulada. La lista se actualiza manualmente en HTML y el carrusel y los filtros dinámicos locales se simplifican a una distribución estática.
- [x] Construir Acreditaciones y presentar las cifras institucionales.
  - Acreditaciones construida y verificada en las cuatro resoluciones con los trece logotipos locales a color y una galería estática centrada mediante Flexbox. Se conserva la ocultación móvil de la portada original. Contadores construido y verificado en las cuatro resoluciones con las cifras finales 47, 33K+, 100+ y Top 5 en HTML, CSS Grid y un fondo oscuro con líneas decorativas estáticas mediante bordes, sombras y pseudoelementos. La animación incremental y el Canvas original se simplifican a una representación estática; las cifras se actualizan manualmente.
- [x] Construir el pie y los accesos flotantes.
  - Pie de página construido y verificado en las cuatro resoluciones con HTML5, Flexbox, CSS Grid, logotipo y fondo locales, una capa verde RGBA y los 18 enlaces de referencia. Los cuatro grupos institucionales se ocultan en móvil como en el original; permanecen los avisos legales y las seis redes sociales. Accesos flotantes construidos y verificados en las cuatro resoluciones con enlaces fijos, paneles activados mediante anclas y la pseudoclase `:target`, formularios HTML y elementos `details`. Los paneles se muestran bajo el pie y el espacio final mantiene accesibles sus enlaces. El aviso de cookies se abre a petición del usuario y permite seleccionar y restablecer opciones ilustrativas sin gestionar cookies ni almacenar preferencias. Accesibilidad ofrece orientación sobre herramientas del navegador y del dispositivo, sin modificar el contenido de la página. El asistente presenta preguntas frecuentes y enlaces oficiales sin chat real ni IA. Playwright comprobó la apertura, cierre, navegación por teclado, controles y acceso al pie con los paneles abiertos y cerrados.
  - Revisión de Daniel en las cuatro resoluciones: los accesos ocupan el espacio reservado al final del documento mientras existe foco en la página, sin cubrir los controles de cookies ni el formulario de Eventos durante su uso. Se verificaron los enlaces del pie, el foco y los formularios. Noticias tiene imágenes de fondo de altura uniforme con nombres accesibles. Galerías conserva sus doce recursos en distribución estática con encuadres ajustados, y se mejoraron el contraste de Eventos, el espaciado de Alumni y los fondos decorativos.

### Ambos

- [x] Integrar los bloques y los recursos compartidos en `feature/martin`. La incorporación definitiva a `main` queda para el Pull Request final.
- [x] Adaptar la distribución a escritorio, tableta y celular. Verificado en Edge en las cuatro resoluciones acordadas.
- [x] Probar el contenido, los enlaces y los controles nativos y revisar el cumplimiento de las restricciones académicas. Auditoría 6A, correcciones 6B y comprobación estática y funcional 6C.

## Fase 6. Verificación y comparación

- [x] Revisar los enlaces y botones de ambas portadas. En 6C se contrastaron los destinos con el inventario y las sustituciones, se comprobaron las anclas y los formularios GET y se efectuó un muestreo HTTP sin credenciales. Se documentó también la corrección posterior del destino de Convocatorias. Las incidencias externas y la cobertura están registradas en `.playwright-mcp/fase-6c/VALIDACION-FINAL.md`.

- [x] Ambos. Eliminar los delimitadores temporales y verificar que los clones finales se entregan solo con HTML y CSS, sin comentarios ni JavaScript. Verificados los 17 pares retirados por portada y las ocho pruebas posteriores en Edge.
- [x] Ambos. Ejecutar pruebas con Playwright a 1920 × 1080, 1366 × 768, 768 × 1024 y 390 × 844. Auditoría integral en 6A y regresiones dirigidas con Edge en 6B.
- [x] Ambos. Corregir los problemas detectados y volver a probar los componentes afectados. En 6B se verificaron los reemplazos institucionales, la reducción de movimiento, los ajustes del buscador y del encabezado, las acciones de las sedes y la transición a Galerías. El diagnóstico y las diferencias visuales restantes constan en `.playwright-mcp/fase-6b/CORRECCIONES.md`.
- [x] Completar la [comparación de las tres versiones](COMPARACION.md) con evidencia verificable. La fase 6D reunió las mediciones reproducibles, las pruebas anteriores y la propuesta de conclusiones técnicas.
- [ ] Ambos. Revisar conjuntamente la documentación y validar las conclusiones técnicas de 6D. Esta revisión y la aprobación del Pull Request definitivo requieren confirmación humana. El informe académico formal se redactará cuando se reciba el formato del docente.
