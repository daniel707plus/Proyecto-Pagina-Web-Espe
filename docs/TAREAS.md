# Tareas y responsabilidades

Cada integrante implementará su bloque en las dos portadas con HTML5 y CSS3. El [alcance de AGENTS.md](../AGENTS.md) excluye las páginas internas y mantiene los destinos institucionales verificados. La [guía de conocimientos](CONOCIMIENTOS.md) define las técnicas permitidas en cada versión.

## Reparto y delimitadores de la portada

Cada clave de la tabla aparece en ambos `index.html` como un par de comentarios. Se usa el mismo texto en la apertura `<!-- INICIO CLAVE -->` y en el cierre `<!-- FIN CLAVE -->`, sustituyendo `CLAVE` por la entrada exacta de la tabla. El bloque de encabezado contiene los accesos y las navegaciones. Los menús desplegables están dentro de la navegación principal.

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
- [ ] Ambos. Revisar el reparto de trabajo, el alcance y los acuerdos tecnológicos.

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

- [ ] Implementar Oferta Académica y las galerías.
- [ ] Implementar Alumni y Noticias.
- [ ] Implementar Eventos y sus controles.
- [ ] Implementar Acreditaciones y Contadores.
- [ ] Implementar el pie y los accesos flotantes.

### Ambos

- [ ] Integrar los bloques y los recursos compartidos.
- [ ] Adaptar la distribución a escritorio, tableta y celular.
- [ ] Probar la navegación, la interacción por teclado y los estados de cada componente.

## Fase 5. Clon académico

### Martín

- [x] Definir los estilos generales iniciales con las técnicas acordadas.
- [x] Construir el encabezado, los accesos rápidos, la barra principal, los siete desplegables y la navegación móvil con las técnicas HTML y CSS permitidas. Verificado en Edge a 1920 × 1080, 1366 × 768, 768 × 1024 y 390 × 844. Se contrastaron los 136 enlaces con el inventario local de la portada.
  - Los desplegables nativos se activan por clic, teclado o tacto. El menú móvil se abre dentro de la página mediante un anclaje CSS y se cierra con «Cerrar menú». La apertura por puntero del original y su panel lateral se sustituyen por esos controles.
- [x] Representar el carrusel principal con las tres imágenes locales y un ciclo CSS de seis segundos por sede. Verificado en Edge a 1920 × 1080, 1366 × 768, 768 × 1024 y 390 × 844, con indicadores, pausa, reanudación y movimiento reducido. La vista en lista permite acceder directamente a las tres sedes y sustituye el avance manual entre diapositivas.
- [x] Construir el formulario de carreras y la sección de Investigación e Innovación. Verificado en las cuatro resoluciones con envío GET y los cuatro parámetros del catálogo, los destinos de las tarjetas, recursos locales, distribución adaptable y revisión de las restricciones académicas. Las capturas completas y comparaciones de la fase 5B se guardaron en `.playwright-mcp/fase-5b/`.

### Daniel

- [ ] Construir la Oferta Académica y las galerías.
- [ ] Construir Alumni, Noticias y Eventos.
- [ ] Construir Acreditaciones y presentar las cifras institucionales.
- [ ] Construir el pie y los accesos flotantes.

### Ambos

- [ ] Integrar los bloques y los recursos compartidos.
- [ ] Adaptar la distribución a escritorio, tableta y celular.
- [ ] Probar el contenido, los enlaces y los controles nativos y revisar el cumplimiento de las restricciones académicas.

## Fase 6. Verificación y comparación

- [ ] Revisar todos los enlaces y botones de ambas portadas. Comprobar los anclajes locales y los destinos institucionales originales, incluidos los formularios GET.

- [ ] Ambos. Eliminar los delimitadores temporales y verificar que los clones finales se entregan solo con HTML y CSS, sin comentarios ni JavaScript.
- [ ] Ambos. Ejecutar pruebas con Playwright a 1920 × 1080, 1366 × 768, 768 × 1024 y 390 × 844.
- [ ] Ambos. Corregir los problemas detectados y volver a probar los componentes afectados.
- [ ] Ambos. Completar la [comparación de las tres versiones](COMPARACION.md) con evidencia verificable.
- [ ] Ambos. Revisar la documentación y redactar las conclusiones del proyecto.
