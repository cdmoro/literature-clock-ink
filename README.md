# Literature Clock Ink

Generador de relojes literarios para pantallas e-ink. Incluye un generador PNG para macOS, catálogos JSON y una web VitePress en 17 idiomas.

## Empezar

El generador requiere macOS, Python 3.9 o posterior y las herramientas de línea de comandos de Xcode. Usa las fuentes disponibles en macOS.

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

Las imágenes se guardan en `images/<nombre>-<orientación>-<tema>-<fuente>-<idiomas>-<huella>/<idioma>/HHMM.png`. Por ejemplo, `images/literary-clock-vertical-light-serif-es-ES-<huella>/`. La huella permite reanudar la misma configuración. Los colores personalizados se identifican con `custom` y las selecciones de más de tres idiomas con `multi-N`. `--out mi-reloj` y `--out images/mi-reloj` apuntan a `images/mi-reloj`. La carpeta de salida debe permanecer dentro de `images/`. Las muestras de `sample` se guardan por defecto en `images/samples`. Cada idioma ocupa 1.440 archivos. El manifiesto describe la selección y el diseño. Se puede reanudar la generación y usar `--overwrite` para regenerar archivos existentes del mismo diseño.

## Dispositivos y dimensiones

Listá los perfiles de pantalla con `python3 clock.py devices`. El diseñador permite elegir un Kindle, Kobo, un panel Waveshare o un tamaño personalizado.

```sh
python3 clock.py --device kobo-clara-bw --layout horizontal generate --locales es-ES
python3 clock.py --layout vertical --width 800 --height 1200 generate --locales es-ES
```

Los perfiles definen las dimensiones de las imágenes. El reproductor incluido es para Kindle y requiere pruebas en el dispositivo. Para Kobo y paneles independientes se necesita un método de visualización compatible con su sistema.

Referencias de dimensiones: [Paperwhite 1](https://kindle.s3.amazonaws.com/Kindle_Paperwhite_Users_Guide_enUS.pdf), [Paperwhite 2 y 3](https://blog.the-ebook-reader.com/2015/07/04/kindle-paperwhite-3-review-video/), [Kobo](https://www.kobo.com/blog/kobos-spring-2024-update-on-new-features-and-fixes), [Waveshare 7.5 V2](https://www.waveshare.com/wiki/7.5inch_e-Paper_HAT_Manual).

## Usar el reloj en un Kindle

Cada generación contiene dos carpetas independientes. Copiá `LiteraryClock` a la raíz del Kindle y `literaryclock.koplugin` a la carpeta `plugins` de KOReader. Consultá la [guía para Kindle](docs/guide/kindle.md).

La guía explica cómo abrir Literature Clock desde el menú de KOReader. Al tocar la pantalla podés pausar, reanudar o salir. El complemento requiere validación en un Kindle físico.

Como alternativa, desde una terminal disponible en el dispositivo, dentro de `LiteraryClock`, `sh play.sh --once` muestra la imagen del minuto actual y `sh play.sh` mantiene el reloj actualizado. Detenelo con Ctrl+C.

El reproductor usa `eips`. La prueba en un Paperwhite físico sigue pendiente. La suspensión o la interfaz pueden interrumpir la pantalla. No se configura el inicio automático.

## Diseñar el reloj

Requiere Node.js 22 o posterior.

```sh
npm ci
npm run docs:dev
```

La web ofrece un diseñador interactivo con comandos copiables y guías en español e inglés. La vista del diseñador es aproximada. Para comprobar el PNG real usá `clock.py sample` o la vista local con `python3 clock.py preview`.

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

El proyecto genera recursos y un manifiesto para Kindle e incluye un complemento experimental para KOReader. Su funcionamiento en un Kindle físico y los controladores de pantallas e-ink independientes quedan pendientes de pruebas en hardware.

## Desarrollo

```sh
python3 -m unittest discover -s tests -v
python3 scripts/update-showcase.py
npm run docs:build
```

Los CSV proceden de [Literature Clock](https://github.com/cdmoro/literature-clock/tree/main/quotes). Las citas, traducciones y fuentes conservan sus derechos respectivos. Revisá las notas de terceros del repositorio original antes de redistribuirlas. No se ha elegido una licencia para el código de este prototipo.

## Color y releases

El showcase permite elegir colores de texto, resaltado y fondo, y comparar la vista monocromática con la de color. La salida `--display color` conserva RGB para pantallas compatibles. `--display mono` convierte a grises. La simulación web es aproximada.

```sh
python3 clock.py --display color --text-color '#17365d' --highlight-color '#c03d21' --background-color '#f7e8c5' generate --locales es-ES
```

`VERSION` controla la publicación de paquetes básicos. Al subir a `main` un cambio de ese archivo, GitHub Actions comprueba la versión y genera una release si todavía no existe. La configuración de los paquetes está en `releases/basic.json`. Cada idioma se entrega en un ZIP independiente junto con `SHA256SUMS`.

```sh
python3 scripts/build-release.py --dry-run
python3 scripts/build-release.py --out release-assets
```

El workflow usa un ejecutor macOS porque el renderizador depende de AppKit. No usa artefactos temporales de Actions para almacenar los ZIP. Consultá las guías de releases en la web para límites y costos. No se ha ejecutado una publicación remota.

## Vista previa de Python

```sh
python3 clock.py preview
```

Abre un servidor local en http://127.0.0.1:8765. Renderiza el PNG real con Swift y las fuentes de macOS bajo demanda. Sirve para comprobar la tipografía, el ajuste y los colores antes de generar la colección. La web VitePress ofrece una maqueta interactiva y comandos copiables.

La documentación está disponible en los idiomas del reloj. Las guías se generan desde `docs/.vitepress/i18n.json` mediante `python3 scripts/update-doc-locales.py`. Las guías principales en español e inglés se mantienen por separado.
