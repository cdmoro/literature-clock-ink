# Reloj de texto para KOReader

En el [diseñador](/design-your-clock), elegí Texto para KOReader, configurá el reloj y descargalo directamente. Podés descargar solo el reloj, solo el plugin o ambos con instrucciones. El ZIP conjunto incluye `LiteratureClock/` y `koreader/plugins/`. Combiná esas carpetas con las existentes para conservar tus otros relojes y complementos.

La web arma el reloj en el navegador con los catálogos publicados. El plugin tiene una descarga fija por versión. No necesitás instalar Python para usar este flujo.

El reloj de texto guarda las citas en JSON y compone la pantalla en KOReader. El mismo complemento Literature Clock reproduce los relojes de imágenes y de texto.

## Generar

```sh
python3 clock.py --header time_language --attribution author_title generate --format text --quote-set one --locales es-ES
```

Por defecto se guarda una cita por minuto. Usá `--quote-set all` para conservar las alternativas. Con varios idiomas, KOReader elige uno al azar para cada minuto. En los controles podés fijar un idioma o volver a Aleatorio. Con un solo idioma, el selector se oculta.

```sh
python3 clock.py --header language --attribution title --body-align left generate --format text --locales es-ES en-US
```

Las opciones de atribución son `title_author`, `author_title`, `inline`, `title`, `author` y `none`. También se pueden configurar la cabecera, su alineación, el formato de hora, la alineación de la cita y la atribución, el tema y los colores desde el [diseñador](/design-your-clock).

Los fondos decorativos y bordes se exportan juntos como `background.png`, una sola imagen estática por reloj. Las citas se dibujan en KOReader sobre esa imagen. Los relojes sin decoración no necesitan ese archivo. La demo permite elegir una fuente concreta para la vista y guarda su nombre en el reloj. Para que KOReader la use, instalala en el dispositivo y reinicialo; si no está disponible, el reloj usa una familia genérica. También podés elegir una fuente ya instalada desde los controles del plugin. Las opciones serif, sans y monospace siguen disponibles como alternativas.

La opción de idioma de la cabecera funciona en ambos formatos. En el reloj de texto, tocá la pantalla y usá los controles para elegir fuente, alinear la cita, mostrar u ocultar la cabecera y la atribución, y ajustar la alineación de ambas. Estos cambios duran mientras el reloj está abierto; al volver a iniciarlo se recupera el diseño generado. El selector de idioma durante la reproducción también está disponible en el reloj de texto. En el de imágenes, los idiomas y la rotación se definen al generar el reloj.

## Instalar

Copiá `LiteratureClock/` a la raíz del almacenamiento del Kindle y `literatureclock.koplugin/` a `koreader/plugins/`. Reiniciá KOReader y abrí Literature Clock. Si ya tenés un reloj instalado, colocá el nuevo catálogo en `LiteratureClock/nombre/` para conservar ambos.

Mientras el reloj funciona, el complemento puede mantener despiertos los dispositivos compatibles. Podés desactivar esta opción desde sus controles. Al pausar o salir se libera la solicitud. Consume más batería.

Para usar Literature Clock en la pantalla de reposo de KOReader, activá **Reloj en pantalla de reposo** en el menú principal de KOReader. El plugin dibuja el reloj al entrar en reposo; la imagen queda fija hasta el siguiente ciclo de despertar y reposo. Se usa el primer reloj instalado hasta que abras otro, que pasa a ser el seleccionado.

Los paquetes de texto de las versiones publicadas incluyen `LiteratureClock/`. Descargá también el complemento independiente de KOReader.
