# Generuj obrazy

## Generowanie z podstawowym wyglądem

Aby wygenerować obrazy z domyślnym wyglądem, uruchom to polecenie w folderze projektu. Utworzy obraz na każdą minutę w wybranym języku w images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales pl-PL
```

## Opcjonalnie · Dostosuj wygląd

[Zaprojektuj zegar](/pl-PL/design-your-clock)

Wybierz projekt w showcase i skopiuj polecenie. Powstaje obraz na każdą minutę i język.

<a id="interactive-preview"></a>

## Interaktywny podgląd lokalny

Oprócz szybkiej próbki w `generate` polecenie `python3 clock.py preview` otwiera interaktywny podgląd lokalny, w którym można sprawdzać ustawienia i oglądać rzeczywisty PNG.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
