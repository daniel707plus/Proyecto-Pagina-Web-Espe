# Conocimientos y acuerdos de implementación

Estas reglas son acuerdos internos del equipo, basados en el alcance y los conocimientos declarados para los dos primeros parciales. El equipo podrá contrastar este registro con el sílabo y los ejercicios del curso cuando los incorpore como referencia. La meta de ambos clones es alcanzar la mayor fidelidad visual posible dentro de su alcance. El código académico debe ser comprensible para estudiantes de Fundamentos de Sistemas Web.

## Clon avanzado

- HTML5 semántico y CSS3 moderno, con Flexbox, Grid, variables y funciones CSS.
- Animaciones, transiciones y componentes responsive.
- JavaScript nativo para manipulación del DOM, eventos, carruseles funcionales y menús interactivos.
- Accesibilidad mediante teclado y optimización de recursos.
- Evitar frameworks y dependencias innecesarias.

## Clon académico

| Área | Recursos permitidos |
|---|---|
| HTML5 | Etiquetas semánticas, `div`, `span`, listas, enlaces, imágenes, formularios, tablas y multimedia cuando corresponda. |
| CSS y selectores | CSS externo, selectores de etiqueta, clase e identificador, selectores descendientes, pseudoclases y pseudoelementos. |
| Distribución y posición | Flexbox, CSS Grid, `display`, `position: relative`, `absolute`, `fixed` y `sticky`, `float`, `clear` y `gap`. |
| Modelo de caja | Box Model, `box-sizing`, márgenes, rellenos, ancho, alto, bordes, `border-radius` y `box-shadow`. |
| Apariencia y unidades | Colores HEX, RGB y RGBA, imágenes de fondo, `px`, `rem`, `em`, porcentajes, `vh` y `vw`. |
| Adaptación y movimiento | Media queries, enfoque Mobile First, `transform`, `transition`, `animation` y `@keyframes`. |
| Tipografía e iconos | Fuentes externas y Font Awesome para iconos. |

### Evitar inicialmente

Variables CSS, `z-index`, `overflow`, `opacity`, `linear-gradient()`, `calc()`, `clamp()`, `object-fit`, selectores avanzados como `:nth-child()` y SVG escrito directamente en HTML.

Si se necesita una excepción, el equipo propone primero una alternativa sencilla con recursos permitidos. Si esa alternativa resulta insuficiente, se explica la propiedad que se quiere incorporar, su beneficio concreto y el lugar donde se aplicaría para que ambos integrantes puedan acordarla.

### Prohibido por acuerdo del equipo

JavaScript, TypeScript, React, Angular, Vue, Bootstrap, Tailwind CSS, Sass y SCSS, jQuery, librerías de carruseles y frameworks de animación.
