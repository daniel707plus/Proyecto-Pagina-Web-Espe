# Proyecto-Pagina-Web-Espe

Proyecto grupal de **Fundamentos de Sistemas Web** de la **Universidad de las Fuerzas Armadas ESPE**. El objetivo es desarrollar dos implementaciones independientes de la portada institucional y compararlas con la referencia pública en estructura, diseño responsive, interacción y mantenimiento.

El alcance es la portada completa, desde el encabezado hasta el pie, incluidos los accesos flotantes. Las páginas internas, la autenticación, las bases de datos y los servicios del portal quedan fuera del desarrollo. Los enlaces llevan a los destinos institucionales de referencia o a los reemplazos oficiales documentados en la validación final. [Portal público de la ESPE](https://www.espe.edu.ec/) · [Comparación técnica](docs/COMPARACION.md)

## Integrantes y responsabilidades

| Integrante | GitHub | Responsabilidad en ambas portadas |
|---|---|---|
| Martín Palacios | `mspalacios2-lab` | Encabezado, accesos rápidos, navegación, carrusel de sedes, buscador de carreras e Investigación e Innovación. Su trabajo de estilo se encuentra en `css/superior.css`. |
| Daniel | `daniel707plus` | Oferta Académica, Galerías, Alumni, Noticias, Eventos, Acreditaciones, Contadores, pie y accesos flotantes. Su trabajo de estilo se encuentra en `css/inferior.css`. |

Los archivos `general.css` contienen la base de estilos acordada para cada clon. El reparto detallado y la secuencia de secciones se conservan en el registro de tareas. [Tareas y responsabilidades](docs/TAREAS.md)

## Versiones y tecnologías

| Versión | Propósito | Tecnología |
|---|---|---|
| Original | Referencia local para estudiar la portada pública y su comportamiento. | WordPress, CSS y JavaScript del portal, con componentes y extensiones descritos en el análisis. |
| Clon avanzado | Implementación desarrollada con apoyo de IA y recursos modernos de diseño e interacción. | HTML5 y CSS3, Flexbox, Grid, selectores relacionales, animaciones y controles nativos. |
| Clon académico | Implementación basada en los conocimientos de los dos primeros parciales. | HTML5 y CSS3 con los selectores, propiedades y técnicas acordados en el curso. |

Los clones usan HTML y CSS y se abren sin compilación, dependencias de Node ni servidor de aplicaciones. Python y Playwright se usan como herramientas externas para preparar recursos y comprobar las portadas. [Análisis de la referencia](docs/ANALISIS.md) · [Tecnologías y acuerdos](docs/CONOCIMIENTOS.md)

## Estructura del repositorio

```text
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
assets/                      Recursos locales compartidos
original/                    Copia local y registros de la referencia
scripts/
├── descargar_original.py    Copia el HTML y los CSS de la portada pública
├── descargar_recursos.py    Obtiene los recursos usados por los clones
└── recursos-portada.csv     Manifiesto de recursos y sus URL
docs/                        Análisis, comparación, inventario y seguimiento
AGENTS.md                    Acuerdos de trabajo del equipo
```

GitHub contiene el código de los clones, los scripts, el manifiesto y la documentación versionada. Las imágenes, iconos, fuentes y videos descargados se guardan bajo carpetas `terceros-local` en `assets/`. La copia de la portada original, sus catálogos y registros se generan en `original/`. Estas descargas y las evidencias de Playwright en `.playwright-mcp/` están excluidas de Git. La redistribución de los materiales del portal no se ha verificado. [Reglas de exclusión](.gitignore) · [Procedencia y uso de recursos](docs/RECURSOS.md)

## Preparación en Windows con PowerShell

Para ver ambas portadas se necesita un navegador actualizado. Las validaciones se hicieron con Microsoft Edge. Para obtener los recursos se necesita **Python 3.10 o posterior** y conexión a Internet. Los scripts usan la biblioteca estándar de Python.

Desde la raíz del repositorio en PowerShell, comprueba Python y descarga primero las imágenes, iconos y fuentes. El segundo comando de descarga obtiene los tres videos del clon avanzado.

```powershell
python --version
python .\scripts\descargar_recursos.py
python .\scripts\descargar_recursos.py --videos
```

Si `python` no está en el PATH y tienes el lanzador de Windows, usa `py` en su lugar. El descargador lee el manifiesto, comprueba las respuestas y reutiliza archivos locales válidos. Los videos son necesarios para ver el carrusel avanzado con movimiento en las vistas compatibles. Las imágenes de las sedes sirven de respaldo en móvil y con movimiento reducido. Los resultados quedan en `original/descarga-recursos.json`, y el catálogo local de imágenes y fuentes en `original/catalogo-recursos.html`. [Procedimiento de descarga y verificación](docs/RECURSOS.md) · [Manifiesto](scripts/recursos-portada.csv)

La copia del portal original solo se necesita para el análisis. Para obtener una captura local nueva de su HTML y sus hojas de estilo, ejecuta lo siguiente desde la raíz. El DOM renderizado y las mediciones históricas se obtuvieron en una sesión aparte de Playwright. [Procedimiento de la referencia original](docs/ORIGINAL.md)

```powershell
python .\scripts\descargar_original.py
```

## Ejecución local de las dos portadas

Desde PowerShell en la raíz, abre los HTML con el navegador predeterminado.

```powershell
Invoke-Item .\clon-ia\index.html
Invoke-Item .\clon-academico\index.html
```

Para servirlas por HTTP en tu equipo, mantén abierta la terminal con este comando.

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Abre [el clon avanzado](http://127.0.0.1:8000/clon-ia/) o [el clon académico](http://127.0.0.1:8000/clon-academico/). Pulsa **Ctrl+C** para detener el servidor. Las comprobaciones documentadas se hicieron sobre la copia de trabajo con los recursos locales presentes.

## Limitaciones conocidas

- Los formularios de carreras y eventos son GET nativos. El catálogo y los resultados dependen del portal institucional. El asistente muestra orientación y enlaces, y el consentimiento es una demostración local.
- El académico usa imágenes de sedes, galerías y contadores estáticos, y un acceso móvil basado en anclas. El avanzado depende del soporte del navegador para algunas funciones modernas de CSS. En estado de pausa o de movimiento reducido muestra la imagen estática de la sede. El medio oculto puede seguir activo internamente.
- Las validaciones cubren cuatro resoluciones y una selección de destinos externos. El inventario distingue las respuestas HTTP verificadas de los destinos revisados documentalmente. Las noticias, eventos, recursos y enlaces externos pueden cambiar.

## Estado y documentación

Las dos portadas están implementadas, integradas y verificadas en `feature/martin`. El Pull Request #3 de Daniel se incorporó a `main`. La comparación técnica está documentada. La revisión conjunta, la aprobación del próximo Pull Request y la incorporación definitiva de ambas portadas a `main` siguen pendientes.

- [Análisis del portal original](docs/ANALISIS.md)
- [Copia local y método de captura](docs/ORIGINAL.md)
- [Recursos, descarga y reutilización](docs/RECURSOS.md)
- [Alcance técnico y conocimientos](docs/CONOCIMIENTOS.md)
- [Comparación de las tres versiones](docs/COMPARACION.md)
- [Inventario original de enlaces](docs/inventario-enlaces-espe.csv)
- [Tareas y evidencias de validación](docs/TAREAS.md)
