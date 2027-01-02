# E-reader

Для установки Literature Clock на электронную читалку часы используют плагин KOReader. Нужен прибор с установленным и работающим KOReader, например Kindle, Kobo или PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Текстовые часы для KOReader

Настройте текстовые часы и скачайте их для KOReader. Python не нужен.

[Текстовые часы для KOReader](/en/guide/text-clock)

## Пример установки на Kindle

Этот пример проверен на Kindle. Плагин использует /mnt/us/LiteratureClock. Путь и режим сна ещё требуют адаптации и проверки на Kobo и PocketBook.

[Kindle](/ru-RU/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>Дополнительные команды CLI</summary>

## Установка нескольких часов

Один плагин позволяет выбирать разные часы в KOReader. У каждых часов свои изображения и настройки.

1. Создайте каждые часы с отдельным --clock-name. Папка вывода может быть общей.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Скопируйте LiteratureClock на Kindle и объедините содержимое с существующей папкой. Часы уже находятся в LiteratureClock/clocks.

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

3. KOReader заменяет дефисы и подчёркивания в имени папки пробелами. english_dark отображается как english dark.

4. Откройте KOReader → Literature Clock и выберите часы. Корректный player.conf прямо в LiteratureClock также появится как часы по умолчанию.


</details>
