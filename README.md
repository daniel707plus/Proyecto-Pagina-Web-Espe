# Proyecto-Pagina-Web-Espe

Proyecto grupal de **Fundamentos de Sistemas Web** de la **Universidad de las Fuerzas Armadas ESPE**.

## Integrantes

| Integrante | GitHub | Rama de trabajo |
|---|---|---|
| Martín Palacios | `mspalacios2-lab` | `feature/martin` |
| Daniel | `daniel707plus` | `feature/daniel` (prevista) |

## Descripción y objetivo

El proyecto parte de la portada institucional de la ESPE. El objetivo general es desarrollar dos implementaciones independientes de esa portada y compararlas con el código original para documentar diferencias en el diseño, el comportamiento y el mantenimiento.

El alcance provisional comprende la página principal completa, desde el encabezado hasta el pie, con el contenido que aparece al desplazarse. Las páginas internas, plataformas institucionales, servicios de autenticación, bases de datos y backend quedan fuera del alcance.

Este es un ejercicio exclusivamente académico que se desarrolla de forma independiente de la institución. [Portal público de referencia](https://www.espe.edu.ec/)

## Versiones y tecnologías previstas

| Versión | Propósito | Tecnologías |
|---|---|---|
| Original | Conservar una referencia local para el análisis y la comparación. | Tecnologías del portal público descritas en el [análisis preliminar](docs/ANALISIS.md). |
| Clon avanzado | Reproducir el diseño y las interacciones de la portada con apoyo de IA. | HTML5 semántico, CSS3 moderno y JavaScript nativo. |
| Clon académico | Reproducir la portada con apoyo de IA dentro de los conocimientos de los dos primeros parciales. | HTML5 y CSS externo, según los [acuerdos de implementación](docs/CONOCIMIENTOS.md). |

## Estructura del repositorio

```text
original/
└── css/
clon-ia/
├── css/
└── js/
clon-academico/
└── css/
assets/
├── imagenes/
├── iconos/
└── fuentes/
docs/
├── ANALISIS.md
├── CONOCIMIENTOS.md
├── TAREAS.md
├── COMPARACION.md
└── inventario-enlaces-espe.csv
AGENTS.md
README.md
.gitignore
```

`assets/` agrupa recursos que el equipo pueda compartir. Cada implementación tendrá sus propios archivos fuente. Los directorios preparados para trabajo posterior se conservan con archivos `.gitkeep`.

## Colaboración con Git

Cada integrante trabaja en su rama de funcionalidad. Antes de editar, comprueba la rama y el estado de Git, revisa las tareas asignadas y conserva los cambios del compañero. El equipo coordina la revisión de los cambios y su integración en `main` mediante solicitudes de incorporación de cambios. Los agentes esperan autorización explícita del usuario local antes de ejecutar commits, push, merge o pull. Las reglas de trabajo están en [AGENTS.md](AGENTS.md) y el reparto provisional en [TAREAS.md](docs/TAREAS.md).

## Estado actual

La inspección preliminar de la portada ya se realizó con Playwright y Edge. Esta fase deja preparada la arquitectura, el [inventario de enlaces](docs/inventario-enlaces-espe.csv) y la [plantilla de comparación](docs/COMPARACION.md). La obtención del código original y el desarrollo de ambos clones están pendientes.
