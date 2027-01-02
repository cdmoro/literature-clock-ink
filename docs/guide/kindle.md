# Kindle

## Reloj de texto para KOReader

Configurá y descargá tu reloj de texto para KOReader. No necesitás Python.

[Reloj de texto para KOReader](/guide/text-clock)

<details>
<summary>CLI avanzado · Kindle</summary>

## Antes de empezar

Necesitás un Kindle con KOReader instalado y funcionando, un cable USB de datos y una computadora. Cargá el Kindle y respaldá tus archivos personales.

## Paso 1 · Obtener las imágenes

[CLI avanzado](/guide/cli) · [Descargar relojes](/guide/releases)

::: info
Si el complemento ya está instalado y actualizado, no hace falta copiarlo de nuevo. Copialo cuando haya una actualización. Para instalar o cambiar un reloj, copiá sus imágenes y su configuración.
:::

## Paso 2 · Copiar al Kindle

Conectá el Kindle por USB. Abrí la carpeta del ZIP descomprimido o la carpeta de salida de la generación. Ahí encontrarás las dos carpetas que vas a copiar.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    es-ES/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Copiá literatureclock.koplugin a koreader/plugins/ en el Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

## Paso 3 · Abrir KOReader

Expulsá el Kindle de la computadora. Desde la pantalla principal del Kindle, abrí KOReader. Si usás KUAL, podés elegir KOReader allí. Si ya estaba abierto al copiar el complemento, salí y volvé a abrirlo para que lo detecte.

## Paso 4 · Abrir Literature Clock

En el menú de KOReader, tocá Literature Clock. El reloj muestra la imagen correspondiente a la hora del Kindle. Tocá la pantalla para pausar, reanudar o salir.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menú de KOReader. La captura muestra el nombre anterior." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menú de KOReader. La captura muestra el nombre anterior.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 mostrando Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 mostrando Literature Clock.</figcaption>
</figure>

Listo. El reloj funciona sin la computadora conectada. Dejalo unos minutos y comprobá que la hora avance.

<details>
<summary>Comprobar y resolver problemas</summary>

Verificá que LiteratureClock/player.conf y las imágenes estén en la raíz del Kindle y el complemento en los plugins de KOReader. Reiniciá KOReader. Si la hora es incorrecta, revisá Hora del dispositivo en la configuración del Kindle. Si la imagen queda congelada, comprobá si entró en suspensión.

</details>

[Tutorial de referencia · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)

</details>
