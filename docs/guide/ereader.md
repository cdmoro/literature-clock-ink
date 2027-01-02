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

## Reloj de texto para KOReader

Configurá y descargá tu reloj de texto para KOReader. No necesitás Python.

[Reloj de texto para KOReader](/guide/text-clock)

## Ejemplo de instalación en Kindle

Este ejemplo se probó con un Kindle. El complemento actual usa la ruta /mnt/us/LiteratureClock. En Kobo y PocketBook todavía hay que adaptar y validar la ruta y el comportamiento de suspensión.

[Kindle](/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>CLI avanzado</summary>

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


</details>
