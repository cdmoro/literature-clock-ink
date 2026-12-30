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

## Пример установки на Kindle

Этот пример проверен на Kindle. Плагин использует /mnt/us/LiteratureClock. Путь и режим сна ещё требуют адаптации и проверки на Kobo и PocketBook.

### Перед началом

Нужны Kindle с работающим KOReader, кабель USB для данных и компьютер. Зарядите Kindle и сохраните копии файлов.

### Шаг 1 · Получить изображения

Выберите создание дизайна для своей коллекции или загрузку изображений для базового пакета. Когда папки LiteratureClock и literatureclock.koplugin готовы, перейдите к шагу 2.

- [Создать часы](/ru-RU/design-your-clock)
- [Скачать изображения](/ru-RU/guide/releases)

::: info
Если плагин уже актуален, скопируйте его снова только после обновления. Для установки или изменения часов скопируйте их изображения и настройки.
:::

### Шаг 2 · Скопируйте на Kindle

Подключите Kindle по USB. Откройте папку распакованного ZIP или папку результата генерации. Там находятся обе папки для копирования.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    ru-RU/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Скопируйте literatureclock.koplugin в koreader/plugins/ на Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### Шаг 3 · Открыть KOReader

Извлеките Kindle из компьютера. Откройте KOReader с главного экрана Kindle. Если используете KUAL, выберите там KOReader. Если он был открыт при копировании, закройте и откройте его снова для обнаружения плагина.

### Шаг 4 · Не давать Kindle засыпать

В KOReader откройте Инструменты (🔧) → Другие инструменты → Keep alive. Нажмите Stay alive, чтобы Kindle не засыпал после закрытия окна. Для обычного сна откройте Keep alive и выберите Close. Расход батареи возрастает. Если KOReader неожиданно завершился, откройте Keep alive и нажмите Close. Проверьте, идёт ли время без касаний.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Откройте More tools во вкладке инструментов." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Откройте More tools во вкладке инструментов.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive включён в меню инструментов." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive включён в меню инструментов.</figcaption>
</figure>

### Шаг 5 · Открыть Literature Clock

В меню KOReader нажмите Literature Clock. Часы показывают изображение для текущего времени Kindle. Коснитесь экрана для паузы, продолжения или выхода.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Меню KOReader с прежним названием." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Меню KOReader с прежним названием.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 с Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 с Literature Clock.</figcaption>
</figure>

Готово. Часы работают без подключённого компьютера. Подождите несколько минут и проверьте, меняется ли время.

<details>
<summary>Проверка и устранение проблем</summary>

Проверьте LiteratureClock/player.conf и изображения в корне Kindle, а плагин в plugins KOReader. Перезапустите KOReader. При неверном времени проверьте время устройства в настройках Kindle. Если кадр замер, проверьте режим сна.

</details>

[Справочный учебник · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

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

