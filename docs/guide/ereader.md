# E-reader

Para instalar Literature Clock en un lector electrónico, el reloj utiliza un complemento de KOReader. Necesitás un dispositivo con KOReader instalado y funcionando, como un Kindle, Kobo o PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Ejemplo de instalación en Kindle

Este ejemplo se probó con un Kindle. El complemento actual usa la ruta /mnt/us/LiteratureClock. En Kobo y PocketBook todavía hay que adaptar y validar la ruta y el comportamiento de suspensión.

### Antes de empezar

Necesitás un Kindle con KOReader instalado y funcionando, un cable USB de datos y una computadora. Cargá el Kindle y respaldá tus archivos personales.

### Paso 1 · Obtener las imágenes

Elegí Diseñar reloj para crear tu colección o Descargar imágenes para usar un paquete básico. Cuando tengas las carpetas LiteratureClock y literatureclock.koplugin, seguí con el paso 2.

- [Diseñar reloj](/design-your-clock)
- [Descargar imágenes](/guide/releases)

::: info
Si el complemento ya está instalado y actualizado, no hace falta copiarlo de nuevo. Copialo cuando haya una actualización. Para instalar o cambiar un reloj, copiá sus imágenes y su configuración.
:::

### Paso 2 · Copiar al Kindle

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

### Paso 3 · Abrir KOReader

Expulsá el Kindle de la computadora. Desde la pantalla principal del Kindle, abrí KOReader. Si usás KUAL, podés elegir KOReader allí. Si ya estaba abierto al copiar el complemento, salí y volvé a abrirlo para que lo detecte.

### Paso 4 · Mantener el Kindle despierto

En KOReader abrí Herramientas (🔧) → Más herramientas → Keep alive. En el aviso, tocá Stay alive para mantener el Kindle despierto después de cerrar el aviso. Para volver al reposo normal, abrí Keep alive y elegí Close. Consume más batería. Si KOReader se cierra inesperadamente, abrí Keep alive y tocá Close para restaurar el comportamiento normal. Comprobá que la hora avance sin tocar la pantalla.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Abrí More tools en la pestaña de herramientas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Abrí More tools en la pestaña de herramientas.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive activado en el menú de herramientas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive activado en el menú de herramientas.</figcaption>
</figure>

### Paso 5 · Abrir Literature Clock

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


<a id="install-multiple-clocks"></a>

## Instalar varios relojes

Un solo complemento permite elegir distintos relojes desde KOReader. Cada reloj tiene su propia carpeta, imágenes y configuración.

1. Generá cada reloj con un nombre distinto usando --clock-name. Podés usar la misma carpeta de salida para todos.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Copiá LiteratureClock al Kindle y combiná su contenido con la carpeta existente. La generación ya coloca cada reloj en clocks dentro de LiteratureClock.

```text
LiteratureClock/
  clocks/
    espanol-clasico/
      player.conf
      es-ES/
        0000.png
        ...
    english_dark/
      player.conf
      en-US/
        0000.png
        ...
```

3. KOReader muestra el nombre de la carpeta reemplazando guiones y guiones bajos por espacios. Por ejemplo, espanol-clasico aparece como espanol clasico.

4. Abrí KOReader → Literature Clock y elegí el reloj. Si todavía tenés un player.conf válido directamente en LiteratureClock, también aparecerá como reloj predeterminado.

