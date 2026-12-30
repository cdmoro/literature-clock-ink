# Создать изображения

## Создание с базовым оформлением

Чтобы создать изображения с оформлением по умолчанию, выполните команду в папке проекта. Она создаст по изображению на каждую минуту для выбранного языка в images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales ru-RU
```

## Необязательно · Настроить оформление

[Создать часы](/ru-RU/design-your-clock)

Выберите дизайн в showcase и скопируйте команду. Создаётся изображение для каждой минуты и языка.

<a id="python-preview"></a>

## Предпросмотр Python

Предпросмотр Python показывает PNG со шрифтами, установленными на компьютере. Проверьте его перед созданием всей коллекции.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
