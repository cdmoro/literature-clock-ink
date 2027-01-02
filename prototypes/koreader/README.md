# Literature Clock Text · prototipo

Esta prueba independiente quedó archivada. El reproductor de texto se integró
en `kindle/koreader/literatureclock.koplugin`. Para generar e instalar relojes
nuevos, consultá la [guía integrada](../../docs/guide/text-clock.md).

Plugin experimental independiente del reproductor de imágenes. Lee un catálogo JSON y compone la pantalla con widgets de texto de KOReader. Ambos plugins pueden instalarse juntos.

## Preparación

Desde la raíz del proyecto:

```sh
python3 scripts/export-text-clock.py \
  --output prototypes/koreader/literatureclocktext.koplugin/data \
  --mode rotate --locales es-ES en-US
```

Para un solo idioma, usar `--mode single --locales es-ES`. Los datos generados se excluyen de Git y se pueden regenerar en cualquier momento. Por defecto se omiten las citas marcadas como no aptas para todo público, igual que en el reloj de imágenes.

Copiar la carpeta completa `literatureclocktext.koplugin`, incluido `data/`, al directorio `plugins/` de KOReader. Reiniciar KOReader y abrir **Literature Clock Text (prototype)** desde el menú principal. Tocar la pantalla del reloj abre los controles para pausar, elegir un idioma, volver al modo automático o salir. El selector muestra los idiomas disponibles y la opción automática. En automático se aplica el modo definido en el catálogo. Los controles se muestran en español si KOReader está configurado en español y en inglés en los demás casos.

La pantalla se pinta con fondo blanco y solicita un refresco con destello al cambiar de minuto o cerrar los controles para reducir las marcas residuales en e-ink.

## Datos

`data/manifest.json` contiene la versión, el modo y el orden de idiomas. Cada archivo `<idioma>.json` contiene claves HHMM con listas de variantes. Cada variante incluye `quote`, `title`, `author`, `highlight` y `fallback`. El exportador reutiliza la selección, las atribuciones y los textos alternativos del proyecto. La selección de variante es estable durante el minuto y puede variar por día. En modo rotativo, el idioma cambia según el minuto del día.

## Alcance de esta prueba

- Hora de cabecera arriba, cita con tamaño adaptable centrada verticalmente en el espacio intermedio y atribución en dos líneas abajo.
- Rotación de idiomas y selección manual durante la sesión.
- La cita usa gris `#5c5c5c` y la expresión horaria negro, ambos con peso normal. El cuerpo se compone con el widget HTML de KOReader.
- La fuente se reduce hasta un mínimo de 20 puntos o el tamaño inicial si es menor. Si la cita aún no cabe, se acorta con puntos suspensivos procurando conservar la expresión horaria.
- La alineación automática del cuerpo es izquierda para escritura LTR y derecha para árabe y hebreo. La cabecera queda centrada y título y autor alineados a la derecha. Se pueden cambiar las alineaciones del cuerpo y la atribución con `--body-align auto|left|center|right` y `--attribution-align left|center|right` al exportar.
- Sin fondos ni ornamentos todavía.
- La fuente y la composición de escrituras complejas dependen de KOReader y de las fuentes disponibles. Árabe, hebreo y CJK requieren pruebas en el dispositivo.
- Las citas muy largas pueden exceder el espacio incluso al tamaño mínimo. Falta validar la composición visual y el refresco en una pantalla e-ink real.

## Dirección del proyecto

El catálogo versionado puede ser compartido por otros lectores. KOReader es un primer destino práctico, mientras que el generador de imágenes sigue disponible para dispositivos que muestran archivos gráficos.

Una futura prueba con ESP32 y un panel e-paper necesitaría una placa, el panel y su controlador compatible, una fuente de alimentación y una forma de mantener la hora. El firmware tendría que resolver almacenamiento, fuentes, salto de línea y refresco del panel. Conviene elegir el panel antes de fijar el diseño del firmware y probar primero una sola cita y la actualización por minuto. No se ha implementado ni probado firmware en este prototipo.
