# Proyecto-Pagina-Web-Espe

Proyecto grupal de **Fundamentos de Sistemas Web** de la **Universidad de las Fuerzas Armadas ESPE**.

## Integrantes

| Integrante | GitHub | Rama de trabajo |
|---|---|---|
| Martín Palacios | `mspalacios2-lab` | `feature/martin` |
| Daniel | `daniel707plus` | `feature/daniel` (prevista) |

## Descripción y objetivo

El proyecto parte de la portada institucional de la ESPE. El objetivo general es desarrollar dos implementaciones independientes de esa portada y compararlas con el código original para documentar diferencias en el diseño, el comportamiento y el mantenimiento.

Ambos clones abarcan exclusivamente la portada principal completa, desde el encabezado hasta el pie, incluido el contenido que aparece al desplazarse. Las páginas internas, las plataformas institucionales, la autenticación, las bases de datos y el backend quedan fuera del proyecto. Los botones y enlaces que salen de la portada conservan sus destinos institucionales originales y verificados.

Este es un ejercicio exclusivamente académico que se desarrolla de forma independiente de la institución. [Portal público de referencia](https://www.espe.edu.ec/)

## Versiones y tecnologías previstas

| Versión | Propósito | Tecnologías |
|---|---|---|
| Original | Conservar una referencia local para el análisis y la comparación. | Tecnologías del portal público descritas en el [análisis preliminar](docs/ANALISIS.md). |
| Clon avanzado | Reproducir la portada con apoyo de IA y técnicas modernas de diseño e interacción. | HTML5 semántico y CSS3 moderno. |
| Clon académico | Reproducir la portada dentro de los conocimientos de los dos primeros parciales. | HTML5 y CSS3 con las técnicas de clase descritas en [CONOCIMIENTOS.md](docs/CONOCIMIENTOS.md). |

Ambos clones excluyen JavaScript por acuerdo del equipo. Las interacciones se compararán según lo que pueda resolverse con HTML nativo y CSS. El original conserva sus tecnologías y la documentación histórica. Playwright, Python y las demás herramientas externas de análisis y pruebas siguen disponibles.

## Estructura del repositorio

```text
original/
└── css/
clon-ia/
├── index.html
└── css/
    ├── general.css
    ├── superior.css
    └── inferior.css
clon-academico/
├── index.html
└── css/
    ├── general.css
    ├── superior.css
    └── inferior.css
assets/
├── imagenes/
├── iconos/
└── fuentes/
docs/
├── ANALISIS.md
├── CONOCIMIENTOS.md
├── TAREAS.md
├── COMPARACION.md
├── ORIGINAL.md
├── RECURSOS.md
└── inventario-enlaces-espe.csv
scripts/
├── descargar_original.py
├── descargar_recursos.py
└── recursos-portada.csv
AGENTS.md
README.md
.gitignore
```

`assets/` agrupa los recursos gráficos que comparten ambas implementaciones. Cada una tiene su propio HTML y sus hojas de estilo. El [procedimiento de recursos](docs/RECURSOS.md) explica cómo obtener los archivos locales que Git excluye y cómo referenciarlos desde los clones.

## Colaboración con Git

Cada integrante trabaja en su rama y en los bloques HTML y la hoja CSS asignados. Los cambios en `general.css` y las integraciones se coordinan entre ambos. El equipo revisa los cambios e integra en `main` mediante solicitudes de incorporación. Los agentes comprueban la rama y el estado de Git antes de editar y esperan autorización explícita del usuario local antes de ejecutar commits, push, merge o pull. [Reglas de trabajo](AGENTS.md) · [Reparto y delimitadores](docs/TAREAS.md)

## Estado actual

La inspección de la portada, la copia local del original y la selección de recursos ya están documentadas. El clon avanzado cuenta con el bloque superior implementado, desde el encabezado hasta Investigación e Innovación. Quedan pendientes las secciones inferiores del avanzado y la implementación visual del académico. [Tareas](docs/TAREAS.md) · [Copia original](docs/ORIGINAL.md) · [Inventario de enlaces](docs/inventario-enlaces-espe.csv) · [Plantilla de comparación](docs/COMPARACION.md)
