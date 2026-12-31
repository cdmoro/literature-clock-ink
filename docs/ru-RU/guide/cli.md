# Параметры командной строки

На этой странице описаны параметры clock.py. Имена параметров и значения вводите в терминале без изменений.

```sh
python3 clock.py generate --locales ru-RU
```

## Экран и макет

`--device` выбирает профиль устройства (список показывает `devices`). `--layout vertical|horizontal` задаёт ориентацию, а `--width` и `--height` — пользовательские размеры. `--body-align auto|left|center|right` выравнивает цитату, `--font-weight regular|bold` задаёт начертание. `--header` выбирает содержимое заголовка; `--header-text` задаёт свой текст с `{{time}}`, `{{locale}}`, `{{language}}`; `--header-align` задаёт выравнивание. `--attribution` и `--attribution-align` управляют отображением названия и автора.

## Шрифты

Используйте `--font serif|sans|monospace`, `--google-font` с названием семейства Google Fonts или `--local-font` с путём к локальному файлу TTF/OTF. Эти два параметра пользовательского шрифта взаимоисключающие. Для первой загрузки Google Fonts нужен интернет.

## Фон, рамка и цвета

`--background-style` выбирает встроенный фон (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` использует локальное изображение PNG, JPEG или WebP (до 10 МБ и 25 мегапикселей). `--border` выбирает рамку. `--theme light|dark` и `--display mono|color` задают палитру; `--text-color`, `--highlight-color`, `--background-color` задают собственные цвета.

## Языки и генерация

`--locales` принимает один или несколько кодов языка либо `all`; `--mode single|fixed|rotate` выбирает один язык или чередование. `--out` задаёт папку вывода, `--clock-name` — имя часов. `--overwrite` заменяет существующие изображения. `--no-review` пропускает проверку образца. `--include-unsafe` и `--config` указываются перед подкомандой.

Если `--locales` не указан, а в файле проекта включён автоматический выбор, используется язык системы, если он поддерживается; иначе используется британский английский (`en-GB`).

`--footer-style` — устаревший параметр совместимости с прежними дизайнами.

## Другие команды

`sample` создаёт одно изображение; `preview` открывает интерактивный просмотр (`--port` меняет порт). `export` экспортирует каталог, `frame` выводит путь к изображению, `devices` и `languages` показывают списки, а `validate` выводит настройки.

Параметры подкоманд: `sample` принимает `--out` и `--time`; `preview` — `--port`; `export` — `--out`; для `frame` обязателен `--time`, также можно указать `--dir`.

```sh
python3 clock.py generate --locales ru-RU
```
