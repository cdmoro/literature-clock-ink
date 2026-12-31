# Literature Clock Ink

Generador de relojes literarios para lectores electrónicos. Incluye un generador PNG en Python, catálogos JSON y una web VitePress.

## Empezar

El generador requiere Python 3.9 o posterior y las dependencias de `requirements.txt`. Funciona con las fuentes instaladas en el equipo. Está preparado para Windows, macOS y Linux.

En Windows, desde PowerShell

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python clock.py validate
python clock.py sample
```

En macOS o Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 clock.py validate
python3 clock.py sample
```

Para generar un idioma

```sh
python3 clock.py generate --locales es-ES
```

Para generar una colección rotativa con otro diseño

```sh
python3 clock.py --layout horizontal --font sans --theme dark --header time_locale generate --locales es-ES ja-JP el-GR --mode rotate
```

Las imágenes se guardan en `images/<nombre>-<orientación>-<tema>-<fuente>-<idiomas>-<huella>/<idioma>/HHMM-1.png`. Por ejemplo, `images/literary-clock-vertical-light-serif-es-ES-<huella>/`. La huella permite reanudar la misma configuración. Los colores personalizados se identifican con `custom` y las selecciones de más de tres idiomas con `multi-N`. `--out mi-reloj` apunta a `images/mi-reloj` automáticamente. La carpeta de salida debe permanecer dentro de `images/`. Si se indica `--out images`, el generador avisa y usa una subcarpeta predeterminada. Las muestras de `sample` se guardan por defecto en `images/samples`. Se genera una imagen por cita disponible y una imagen de error para cada minuto sin citas. Las variantes se llaman `HHMM-1.png`, `HHMM-2.png`, etc. Cada idioma incluye un `counts.txt` con la cantidad de variantes por minuto. KOReader elige una variante de forma seudoaleatoria según la fecha y el minuto, y la mantiene durante todo ese minuto. El manifiesto describe la selección y el diseño. Se puede reanudar la generación y usar `--overwrite` para regenerar archivos existentes del mismo diseño.

## Dispositivos y dimensiones

Listá los perfiles de pantalla con `python3 clock.py devices`. El diseñador permite elegir un Kindle, Kobo, PocketBook, un panel Waveshare o un tamaño personalizado.

```sh
python3 clock.py --device kobo-clara-bw --layout horizontal generate --locales es-ES
python3 clock.py --layout vertical --width 800 --height 1200 generate --locales es-ES
```

Los perfiles definen las dimensiones de las imágenes. El complemento actual usa rutas de Kindle y requiere pruebas en el dispositivo. Para Kobo, PocketBook y paneles independientes se necesita un método de visualización compatible con su sistema.

Referencias de dimensiones: [Paperwhite 1](https://kindle.s3.amazonaws.com/Kindle_Paperwhite_Users_Guide_enUS.pdf), [Paperwhite 2 y 3](https://blog.the-ebook-reader.com/2015/07/04/kindle-paperwhite-3-review-video/), [Kobo](https://www.kobo.com/blog/kobos-spring-2024-update-on-new-features-and-fixes), [PocketBook Era](https://d.otto.de/files/53a14dc6-8327-5b02-8501-7c75ad35e94f.pdf), [PocketBook InkPad 4](https://pocketbook.ch/en-ch/catalog/e-readers/inkpad-4-ch), [Waveshare 7.5 V2](https://www.waveshare.com/wiki/7.5inch_e-Paper_HAT_Manual).

## Usar el reloj con KOReader

[KOReader](https://koreader.rocks/) está disponible para Kindle, Kobo y PocketBook. Consultá la [guía para e-readers](docs/guide/ereader.md) para ver los perfiles y el alcance actual del complemento.

Cada generación contiene dos carpetas independientes. Copiá `LiteratureClock` a la raíz del Kindle y `literatureclock.koplugin` a la carpeta `plugins` de KOReader. Consultá la [guía para Kindle](docs/guide/kindle.md).

La guía explica cómo abrir Literature Clock desde el menú de KOReader. Al tocar la pantalla podés pausar, reanudar o salir. El complemento requiere validación en un Kindle físico.

Como alternativa, desde una terminal disponible en el dispositivo, dentro de `LiteratureClock`, `sh play.sh --once` muestra la imagen del minuto actual y `sh play.sh` mantiene el reloj actualizado. Detenelo con Ctrl+C.

El reproductor usa `eips`. La prueba en un Paperwhite físico sigue pendiente. La suspensión o la interfaz pueden interrumpir la pantalla. No se configura el inicio automático.

## Diseñar el reloj

Requiere Node.js 22 o posterior.

```sh
npm ci
npm run docs:dev
```

La web ofrece un diseñador interactivo con comandos copiables y guías en español e inglés. La vista del diseñador es aproximada. `clock.py generate` muestra una imagen real antes de generar la colección; `python3 clock.py preview` abre una vista interactiva local para probar ajustes.

```sh
npm run docs:build
npm run docs:preview
```

El sitio estático se construye en `docs/.vitepress/dist`. Para publicar bajo una ruta de GitHub Pages, configurá la base con el nombre del repositorio al construir

```sh
DOCS_BASE=/nombre-del-repo/ npm run docs:build
```

El sitio generado puede publicarse como contenido estático. No se ha configurado un despliegue automático.

## Configuración

`project.json` define diseño, idiomas y filtros. Los parámetros de línea de comandos permiten sobrescribirlo. Las opciones globales van antes de la orden.

```sh
python3 clock.py --help
python3 clock.py languages
python3 clock.py --config examples/horizontal-rotate.json generate
python3 clock.py export --locales es-ES ja-JP --out catalogue.json
```

Se admiten orientación y resolución, familias serif, sans y monospaced, tema claro u oscuro, cabecera, atribución y alineación. Las fuentes de sustitución del sistema cubren caracteres que una familia no incluya. Revisá las muestras de cada alfabeto. El tema oscuro es una opción visual y no garantiza ahorro energético en e-ink.

La vista local permite editar la configuración y descargar el JSON resultante. La web estática copia comandos equivalentes para las opciones del showcase.

## Estado de dispositivos

El proyecto genera recursos y un manifiesto para Kindle e incluye un complemento experimental para KOReader. El funcionamiento en un Kindle físico queda pendiente de pruebas en hardware.

## Desarrollo

```sh
python3 -m unittest discover -s tests -v
python3 scripts/update-showcase.py
npm run docs:build
```

Los CSV proceden de [Literature Clock](https://github.com/cdmoro/literature-clock/tree/main/quotes). Las citas, traducciones y fuentes conservan sus derechos respectivos. Revisá las notas de terceros del repositorio original antes de redistribuirlas. No se ha elegido una licencia para el código de este prototipo.

## Color y releases

El showcase permite elegir colores de texto, resaltado y fondo, y comparar la vista monocromática con la de color. Por defecto se genera una imagen por minuto (`--image-set one`). `--image-set all` guarda también las citas alternativas de cada minuto, para más variedad a cambio de un bundle más grande. `--display color` conserva RGB para pantallas compatibles. `--display mono` convierte a grises. `--mono-quality 1-8` configura los niveles de gris guardados (por defecto 8): 1 reduce más el tamaño y 8 conserva los 256 niveles. Antes de generar, el CLI estima el peso de las imágenes usando el conteo real de citas y las mediciones en `image-size-benchmarks.csv`; es una referencia basada en una cita representativa.

```sh
python3 clock.py --display color --text-color '#17365d' --highlight-color '#c03d21' --background-color '#f7e8c5' generate --locales es-ES
python3 clock.py generate --mono-quality 6 --locales es-ES
```

`VERSION` controla la publicación. Al subir a `main` un cambio de ese archivo, GitHub Actions comprueba la versión y genera una release si todavía no existe. La configuración de los paquetes básicos está en `releases/basic.json`. Cada idioma se entrega en un ZIP que incluye el plugin. También se publica `literatureclock-koplugin-v<VERSION>.zip` por separado para imágenes generadas con otras herramientas. `SHA256SUMS` incluye todos los ZIP.

```sh
python3 scripts/build-release.py --dry-run
python3 scripts/build-release.py --out release-assets
python3 scripts/build-release.py --plugin-only --out plugin-assets
```

Para instalar una compilación del plugin directamente desde el proyecto, sin generar imágenes ni un ZIP, copiá la carpeta al Kindle conectado:

```sh
python3 scripts/build-release.py --plugin-folder /Volumes/Kindle/koreader/plugins
```

El comando actualiza `literatureclock.koplugin` en la carpeta indicada. Reiniciá KOReader después de copiarlo.

El workflow genera los paquetes en Ubuntu e instala fuentes para la renderización. No usa artefactos temporales de Actions para almacenar los ZIP. Consultá las guías de releases en la web para límites y costos. No se ha ejecutado una publicación remota.

## Vista previa interactiva local

```sh
python3 clock.py preview
```

Abre un servidor local en http://127.0.0.1:8765. Renderiza el PNG con Pillow y las fuentes instaladas en el equipo. Sirve para explorar tipografías, fondos, bordes y colores en vivo. Para una revisión rápida del resultado final antes de crear la colección, usá `generate`, que muestra una imagen temporal y espera confirmación.

La documentación está disponible en los idiomas del reloj. Las guías se generan desde `docs/.vitepress/i18n.json` mediante `python3 scripts/update-doc-locales.py`. Las guías principales en español e inglés se mantienen por separado.


## Tipografía, fondos y bordes de la vista previa

En `python3 clock.py preview` podés elegir las fuentes provistas, agregar una familia de Google Fonts por nombre o cargar un archivo TTF u OTF. La lista y la última selección se guardan en el almacenamiento local del navegador. Los archivos cargados y las fuentes descargadas se conservan en `.cache/design-assets` del proyecto. Conservá esa carpeta si querés reutilizar una fuente local o una foto con la configuración descargada.

Google Fonts requiere conexión para la primera descarga. La vista previa comprueba los caracteres de las citas y atribuciones de cada idioma seleccionado. Si falta alguno, la página y el script de generación muestran una advertencia. Se conserva la fuente elegida y podés generar las imágenes igualmente. La presencia de caracteres es una comprobación de cobertura y no garantiza por sí sola la calidad de la composición tipográfica.

Los fondos disponibles son liso, papel, líneas, puntos, botánico, olas y paisaje. Papel usa una textura continua de grano y fibras suaves que se repite sin bordes visibles. Las ilustraciones y los bordes ornamentales se comparten entre VitePress y el renderizador. También podés cargar una foto PNG, JPEG o WebP de hasta 10 MB y 25 megapíxeles. El renderizador atenúa la textura o foto para conservar la legibilidad. Los bordes disponibles son fino, doble fino, ornamental y art déco. Estas opciones se guardan en la configuración JSON del proyecto.
