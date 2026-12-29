# Kindle

## Перед началом

Нужны Kindle с работающим KOReader, кабель USB для данных и компьютер с проектом. Зарядите Kindle и сохраните личные файлы.

## Шаг 1 · Выберите изображения

[Начало работы](/ru-RU/guide/start)

Подготовьте Python и зависимости по инструкции первых шагов. Выберите профиль модели. Для Paperwhite 2 или 3 замените paperwhite-1 на paperwhite-2 или paperwhite-3. Полная генерация создаёт 1440 изображений на язык. Проверьте свободное место.

Частые разрешения

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Создать часы](/ru-RU/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales ru-RU
```

[Предпросмотр Python](/ru-RU/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales ru-RU --out LiteraryClock
```

## Шаг 2 · Скопируйте на Kindle

Подключите Kindle по USB и откройте его память.

Скопируйте LiteraryClock в корень Kindle. Файл должен быть в /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    ru-RU/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Сенсорное управление в KOReader

Скопируйте literaryclock.koplugin прямо в папку plugins KOReader. Извлеките Kindle и перезапустите KOReader. Выберите Literature Clock в меню. Коснитесь экрана для паузы, продолжения или выхода. KUAL может открыть KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Меню KOReader с прежним названием." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Меню KOReader с прежним названием.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Ежедневное использование

Откройте Literature Clock в меню KOReader. Плагин выбирает изображение по часам Kindle и обновляет его каждую минуту, пока активен. Коснитесь экрана для паузы, продолжения или выхода. Компьютер можно отключить. Сон может прервать обновления. Проверьте, меняется ли минута.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 с Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 с Literature Clock.</figcaption>
</figure>

## Не давать Kindle засыпать

В KOReader откройте Инструменты (🔧) → Другие инструменты → Keep alive. Нажмите Stay alive, чтобы Kindle не засыпал после закрытия окна. Затем откройте Literature Clock. Для обычного сна откройте Keep alive и выберите Close. Расход батареи возрастает. Если KOReader неожиданно завершился, откройте Keep alive и нажмите Close. Проверьте, идёт ли время без касаний.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Откройте More tools во вкладке инструментов." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Откройте More tools во вкладке инструментов.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive включён в меню инструментов." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive включён в меню инструментов.</figcaption>
</figure>

## Выбор языков

Создайте другую коллекцию с rotate для чередования языков. На Kindle сохраните имя LiteraryClock.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Проверка и устранение проблем

Проверьте LiteraryClock/player.conf и изображения в корне Kindle, а плагин в plugins KOReader. Перезапустите KOReader. При неверном времени проверьте время устройства в настройках Kindle. Если кадр замер, проверьте режим сна.

[Справочный учебник · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
