# Generar imágenes

## Generar con el diseño base

Para generar las imágenes con el diseño predeterminado, ejecutá este comando en la carpeta del proyecto. Se crea una imagen por minuto para el idioma indicado, dentro de images/.

Antes de generar la colección, se abre una imagen temporal en el navegador y se muestra su ruta local. Presioná Enter para continuar; escribí n para cancelar y eliminar la muestra. Usá --no-review para omitir este paso.

```sh
python3 clock.py generate --locales es-ES
```

## Opcional · Personalizar el diseño

[Diseñar reloj](/design-your-clock)

Elegí el diseño en el showcase y copiá el comando. Se genera una imagen por minuto e idioma.

<a id="python-preview"></a>

## Vista previa de Python

La vista previa de Python muestra el PNG que se generará con las fuentes instaladas en tu equipo. Revisalo antes de generar toda la colección.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
