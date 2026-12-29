# Kindle

## Antes de empezar

Necesitás un Kindle con KOReader instalado y funcionando, un cable USB de datos y una computadora con el proyecto. Cargá el Kindle y respaldá tus archivos personales.

## Paso 1 · Elegir imágenes

[Primeros pasos](/guide/start)

En la computadora, seguí Primeros pasos para preparar Python y las dependencias. Usá el perfil de tu modelo; para Paperwhite 2 o 3 cambiá paperwhite-1 por paperwhite-2 o paperwhite-3. La generación completa crea 1.440 imágenes por idioma. Comprobá el espacio libre antes de copiar.

Resoluciones habituales

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Diseñar reloj](/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales es-ES
```

[Vista previa de Python](/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales es-ES --out LiteraryClock
```

## Paso 2 · Copiar al Kindle

Conectá el Kindle por USB y abrí su almacenamiento.

Copiá LiteraryClock a la raíz del Kindle. Debe quedar /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    es-ES/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Control táctil con KOReader

Copiá literaryclock.koplugin directamente a la carpeta plugins de KOReader. Expulsá el Kindle y reiniciá KOReader. Buscá Literature Clock en su menú. Tocá la pantalla para pausar, reanudar o salir. KUAL puede abrir KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menú de KOReader. La captura muestra el nombre anterior." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menú de KOReader. La captura muestra el nombre anterior.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Uso diario

Abrí Literature Clock desde el menú de KOReader. El complemento elige la imagen según la hora del Kindle y la actualiza cada minuto mientras está activo. Tocá la pantalla para pausar, reanudar o salir. No necesitás la computadora conectada. La suspensión puede interrumpir las actualizaciones. Comprobá que el minuto cambie después de un rato.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 mostrando Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 mostrando Literature Clock.</figcaption>
</figure>

## Mantener el Kindle despierto

En KOReader abrí Herramientas (🔧) → Más herramientas → Keep alive. En el aviso, tocá Stay alive para mantener el Kindle despierto después de cerrar el aviso. Después abrí Literature Clock. Para volver al reposo normal, abrí Keep alive y elegí Close. Consume más batería. Si KOReader se cierra inesperadamente, abrí Keep alive y tocá Close para restaurar el comportamiento normal. Comprobá que la hora avance sin tocar la pantalla.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Abrí More tools en la pestaña de herramientas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Abrí More tools en la pestaña de herramientas.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive activado en el menú de herramientas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive activado en el menú de herramientas.</figcaption>
</figure>

## Personalizar los idiomas

Generá otra colección con rotate para alternar idiomas. LiteraryClock debe conservar ese nombre en el Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Comprobar y resolver problemas

Verificá que LiteraryClock/player.conf y las imágenes estén en la raíz del Kindle y el complemento en los plugins de KOReader. Reiniciá KOReader. Si la hora es incorrecta, revisá Hora del dispositivo en la configuración del Kindle. Si la imagen queda congelada, comprobá si entró en suspensión.

[Tutorial de referencia · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
