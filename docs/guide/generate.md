# Generar imágenes

## Generar con el diseño base

Para generar las imágenes con el diseño predeterminado, ejecutá este comando en la carpeta del proyecto. Se crea una imagen por minuto para el idioma indicado, dentro de images/.

Antes de generar la colección, se abre una imagen temporal en el navegador y se muestra su ruta local. Presioná Enter para continuar; escribí n para cancelar y eliminar la muestra. Usá --no-review para omitir este paso.

```sh
python3 clock.py generate --locales es-ES
```

## Opciones avanzadas de CLI

Esta guía avanzada explica cómo generar relojes de imágenes desde la terminal. Para el uso habitual, diseñá y descargá un reloj de texto desde la web.

[CLI](/guide/cli)

<a id="interactive-preview"></a>

## Vista previa interactiva local

Además de la muestra rápida de `generate`, `python3 clock.py preview` abre una vista previa interactiva local para probar ajustes y ver el PNG real.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
