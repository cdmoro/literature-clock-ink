# Kindle

## Przed rozpoczęciem

Potrzebujesz Kindle z działającym KOReader, kabla USB do danych i komputera z projektem. Naładuj Kindle i wykonaj kopię plików.

## Krok 1 · Wybierz obrazy

[Pierwsze kroki](/pl-PL/guide/start)

Przygotuj Python i zależności według pierwszych kroków. Wybierz profil modelu. Dla Paperwhite 2 lub 3 zamień paperwhite-1 na paperwhite-2 lub paperwhite-3. Pełne generowanie tworzy 1440 obrazów na język. Sprawdź wolne miejsce.

Typowe rozdzielczości

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Zaprojektuj zegar](/pl-PL/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales pl-PL
```

[Podgląd Python](/pl-PL/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales pl-PL --out LiteraryClock
```

## Krok 2 · Skopiuj na Kindle

Podłącz Kindle przez USB i otwórz jego pamięć.

Skopiuj LiteraryClock do katalogu głównego Kindle. Plik ma być w /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    pl-PL/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Sterowanie dotykowe w KOReader

Skopiuj literaryclock.koplugin bezpośrednio do folderu plugins KOReader. Wysuń Kindle i uruchom ponownie KOReader. W menu wybierz Literature Clock. Dotknij ekranu, aby wstrzymać, wznowić lub wyjść. KUAL może otworzyć KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu KOReader z poprzednią nazwą." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu KOReader z poprzednią nazwą.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Codzienne użycie

Otwórz Literature Clock w menu KOReader. Wtyczka wybiera obraz według czasu Kindle i aktualizuje go co minutę, gdy jest aktywna. Dotknij ekranu, aby wstrzymać, wznowić lub wyjść. Komputer może być odłączony. Uśpienie może przerwać aktualizacje. Sprawdź, czy minuta się zmienia.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 wyświetlający Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 wyświetlający Literature Clock.</figcaption>
</figure>

## Utrzymanie Kindle w stanie czuwania

W KOReader otwórz Narzędzia (🔧) → Więcej narzędzi → Keep alive. Dotknij Stay alive, aby Kindle pozostał aktywny po zamknięciu okna. Następnie otwórz Literature Clock. Aby przywrócić sen, otwórz Keep alive i wybierz Close. Zużywa to więcej baterii. Jeśli KOReader zakończy się niespodziewanie, otwórz Keep alive i wybierz Close. Sprawdź, czy czas płynie bez dotykania ekranu.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Otwórz More tools w narzędziach." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Otwórz More tools w narzędziach.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive włączone w menu narzędzi." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive włączone w menu narzędzi.</figcaption>
</figure>

## Dostosuj języki

Wygeneruj kolejną kolekcję z rotate, aby zmieniać języki. Na Kindle zachowaj nazwę LiteraryClock.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Sprawdzanie i problemy

Sprawdź LiteraryClock/player.conf i obrazy w katalogu głównym Kindle oraz wtyczkę w plugins KOReader. Uruchom ponownie KOReader. Przy złej godzinie sprawdź czas urządzenia w ustawieniach Kindle. Gdy obraz staje, sprawdź uśpienie.

[Poradnik źródłowy · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
