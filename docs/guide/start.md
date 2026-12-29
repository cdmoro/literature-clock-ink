# Primeros pasos

El generador produce imágenes localmente en macOS. La web de documentación permite explorar diseños y copiar el comando correspondiente.

## Preparar el entorno

1. Instalá Python 3.9 o posterior y las herramientas de línea de comandos de Xcode para Swift y AppKit.
2. Abrí una terminal en la carpeta del proyecto.
3. Creá un entorno e instalá Pillow.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Probar antes de generar

Abrí [Diseñar reloj](/design-your-clock) para elegir las opciones. Copiá el comando y ejecutalo en la terminal. Para ver una sola imagen de prueba con la configuración predeterminada

```sh
python3 clock.py sample --out muestras-prueba
```

## Generar

```sh
python3 clock.py generate --locales es-ES
```

La salida está en `images/`, dentro de una carpeta cuyo nombre indica orientación, tema, fuente e idiomas. La huella final distingue configuraciones para poder reanudar la generación. Cada idioma contiene 1.440 archivos llamados `HHMM.png`. El archivo `manifest.json` registra la configuración. Si faltan citas elegibles, se muestra la hora numérica.

Para varios idiomas

```sh
python3 clock.py generate --locales es-ES ja-JP el-GR --mode rotate
```

La rotación se aplica al elegir qué imagen mostrar. No se crean copias adicionales por cada combinación.


[Vista previa de Python](/guide/preview)
