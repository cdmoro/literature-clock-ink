# Создать изображения

## Создание с базовым оформлением

Чтобы создать изображения с оформлением по умолчанию, выполните команду в папке проекта. Она создаст по изображению на каждую минуту для выбранного языка в images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales ru-RU
```

## Дополнительные параметры CLI

В этом расширенном руководстве описана генерация часов-картинок в терминале. Для обычного использования настройте и скачайте текстовые часы на сайте.

[CLI](/ru-RU/guide/cli)

<a id="interactive-preview"></a>

## Интерактивный локальный предпросмотр

Помимо быстрой проверки в `generate`, команда `python3 clock.py preview` открывает интерактивный локальный предпросмотр для настройки параметров и просмотра настоящего PNG.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
