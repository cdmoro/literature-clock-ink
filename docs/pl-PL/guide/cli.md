# Opcje wiersza poleceń

Ta strona opisuje opcje clock.py. Nazwy i wartości opcji wpisuj w terminalu bez zmian.

```sh
python3 clock.py generate --locales pl-PL
```

## Ekran i układ

`--device` wybiera profil urządzenia (listę wyświetla `devices`). `--layout vertical|horizontal` ustawia orientację, a `--width` i `--height` własne wymiary. `--body-align auto|left|center|right` wyrównuje cytat, a `--font-weight regular|bold` ustawia grubość. `--header` wybiera zawartość nagłówka; `--header-text` ustawia własny tekst z `{{time}}`, `{{locale}}`, `{{language}}`; `--header-align` ustawia wyrównanie. `--attribution` i `--attribution-align` sterują wyświetlaniem tytułu i autora.

## Czcionki

Użyj `--font serif|sans|monospace`, `--google-font` z nazwą rodziny Google Fonts albo `--local-font` ze ścieżką do lokalnego pliku TTF/OTF. Tych dwóch opcji własnej czcionki nie można łączyć. Pierwsze pobranie Google Fonts wymaga internetu.

## Tło, ramka i kolory

`--background-style` wybiera wbudowane tło (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` używa lokalnego obrazu PNG, JPEG lub WebP (do 10 MB i 25 megapikseli). `--border` wybiera ramkę. `--theme light|dark` i `--display mono|color` ustawiają paletę; `--text-color`, `--highlight-color` i `--background-color` ustawiają własne kolory.

## Języki i generowanie

`--locales` przyjmuje co najmniej jeden kod języka albo `all`; `--mode single|fixed|rotate` wybiera jeden język lub rotację. `--out` ustawia folder wyjściowy, a `--clock-name` nazwę zegara. `--overwrite` zastępuje istniejące obrazy. `--no-review` pomija sprawdzenie próbki. `--include-unsafe` i `--config` podaj przed podkomendą.

Jeśli pominięto `--locales`, a plik projektu używa wyboru automatycznego, zostanie użyty język systemu, jeśli jest obsługiwany; w przeciwnym razie brytyjski angielski (`en-GB`).

`--footer-style` to starsza opcja zgodności z wcześniejszymi projektami.

## Pozostałe polecenia

`sample` tworzy jeden obraz; `preview` otwiera interaktywny podgląd (`--port` zmienia port). `export` eksportuje katalog, `frame` wypisuje ścieżkę obrazu, `devices` i `languages` wyświetlają listy, a `validate` pokazuje ustawienia.

Opcje podkomend: `sample` przyjmuje `--out` i `--time`; `preview` przyjmuje `--port`; `export` przyjmuje `--out`; `frame` wymaga `--time` i przyjmuje `--dir`.

```sh
python3 clock.py generate --locales pl-PL
```
