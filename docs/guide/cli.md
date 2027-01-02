# Parámetros de línea de comandos

`clock.py` acepta opciones generales antes del subcomando. Las opciones del subcomando van después de `generate`, `sample`, `export` o `frame`.

```sh
python3 clock.py [opciones de diseño] generate [opciones de generación]
```

El diseñador web configura y descarga relojes de texto para KOReader. Esta referencia reúne las opciones avanzadas de CLI, incluida la generación de imágenes.

## Pantalla y composición

| Opción | Valores o uso | Efecto |
| --- | --- | --- |
| `--device` | Perfil, por ejemplo `paperwhite-1`, `kobo-clara-bw` o `pocketbook-era` | Usa las dimensiones del dispositivo. Consultá `python3 clock.py devices` para ver todos los perfiles. |
| `--layout` | `vertical` o `horizontal` | Orientación de la imagen. |
| `--width`, `--height` | Enteros entre 200 y 4096 | Dimensiones personalizadas; se usan en lugar de `--device`. |
| `--body-align` | `auto`, `left`, `center`, `right` | Alineación de la cita. `auto` respeta la dirección del idioma. |
| `--font-weight` | `regular` o `bold` | Peso de la cita. |
| `--header` | `none`, `time`, `locale`, `language`, `time_locale`, `time_language` o `text` | Contenido del encabezado. |
| `--header-text` | Texto; admite `{{time}}`, `{{locale}}`, `{{language}}` y un separador `||` | Texto personalizado del encabezado. Usalo con `--header text`. |
| `--header-align` | `left`, `center`, `right` | Alineación del encabezado. |
| `--attribution` | `none`, `title_author`, `author_title`, `inline`, `author`, `title` | Presentación del título y autor. `author` muestra solo el autor; `title`, solo el libro. |
| `--attribution-align` | `left`, `center`, `right` | Alineación de la atribución. |
| `--footer-style` | Estilo anterior | Opción heredada para compatibilidad con diseños antiguos. |

Ejemplo de tamaño personalizado y encabezado:

```sh
python3 clock.py --width 800 --height 1200 --header text --header-text='Hora: {{time}}' generate --locales es-ES
```

## Fuentes

| Opción | Uso |
| --- | --- |
| `--font` | `serif`, `sans` o `monospace`. |
| `--google-font` | Nombre de una familia de Google Fonts, por ejemplo `--google-font "Source Serif 4"`. Requiere conexión para descargarla la primera vez. |
| `--local-font` | Ruta a un archivo `.ttf` u `.otf` instalado localmente. |

`--google-font` y `--local-font` son excluyentes. Si usás una fuente personalizada, no agregues `--font`.

## Fondo, borde y color

| Opción | Valores o uso | Efecto |
| --- | --- | --- |
| `--background-style` | `plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape` | Fondo integrado. |
| `--background-photo` | Ruta a PNG, JPEG o WebP | Usa una imagen local como fondo. Se admiten imágenes de hasta 10 MB y 25 megapíxeles. |
| `--border` | `none`, `thin`, `double`, `ornament`, `deco` | Borde de la imagen. |
| `--theme` | `light` o `dark` | Paleta monocromática. |
| `--display` | `mono` o `color` | Tipo de pantalla. |
| `--mono-quality` | Entero de `1` a `8` | Niveles de gris para salida monocroma. Por defecto `8`; `1` genera archivos más livianos y `8` conserva todos los niveles. |
| `--text-color`, `--highlight-color`, `--background-color` | Colores hexadecimales, por ejemplo `'#17365d'` | Colores personalizados; se usan con `--display color`. |

Ejemplo con foto propia:

```sh
python3 clock.py --background-photo ./fondo.jpg --background-style plain generate --locales es-ES
```

## Idiomas y generación

| Opción | Valores o uso | Efecto |
| --- | --- | --- |
| `--locales` | Uno o más códigos como `es-ES en-US`, o `all` | Idiomas a generar. |
| `--mode` | `single`, `fixed` o `rotate` | Un idioma fijo o rotación entre varios. `fixed` equivale a `single`. |
| `--out` | Carpeta dentro de `images/` | Carpeta de salida. |
| `--clock-name` | Nombre de reloj | Guarda este reloj dentro de `LiteratureClock/clocks/`. |
| `--overwrite` | Sin valor | Reemplaza imágenes existentes. |
| `--no-review` | Sin valor | Omite la muestra de revisión previa. Por defecto, `generate` abre una muestra y espera confirmación. |
| `--include-unsafe` | Antes del subcomando | Incluye citas marcadas como no aptas para todo público. |
| `--config` | Ruta a JSON | Carga otro archivo de proyecto en vez de `project.json`. |

Si omitís `--locales` y el archivo de proyecto usa la selección automática, se intenta usar el idioma del sistema operativo cuando está disponible. Si no hay una coincidencia compatible, se usa inglés británico (`en-GB`). Podés fijar otro idioma en `project.json` o con `--locales`.

```sh
python3 clock.py generate --locales es-ES en-US --mode rotate --out collection
```

## Otros subcomandos

- `python3 clock.py sample --locales es-ES --time 12:00 --out samples` genera una muestra en la carpeta indicada. `--time` acepta una hora en formato `HH:MM`.
- `python3 clock.py preview` abre la vista previa interactiva local. `--port` cambia el puerto (por defecto `8765`).
- `python3 clock.py export --out catalogue.json` exporta el catálogo de citas.
- `python3 clock.py frame --time 12:00 --dir collection/LiteratureClock` imprime la ruta de una imagen. `--dir` es opcional y permite indicar la carpeta de imágenes.
- `python3 clock.py devices` y `python3 clock.py languages` listan perfiles e idiomas.
- `python3 clock.py validate` muestra la configuración resultante.

Para ver todas las opciones disponibles en tu instalación, usá `python3 clock.py --help` y `python3 clock.py generate --help`.
