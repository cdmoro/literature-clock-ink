# Kindle

## Zegar tekstowy dla KOReader

Zaprojektuj zegar tekstowy i pobierz go dla KOReader. Python nie jest potrzebny.

[Zegar tekstowy dla KOReader](/en/guide/text-clock)

<details>
<summary>Zaawansowane CLI · Kindle</summary>

## Przed rozpoczęciem

Potrzebujesz Kindle z działającym KOReader, kabla USB do danych i komputera. Naładuj Kindle i wykonaj kopię plików.

## Krok 1 · Pobierz obrazy

[Zaawansowane CLI](/pl-PL/guide/cli) · [Pobierz zegary](/pl-PL/guide/releases)

::: info
Jeśli wtyczka jest aktualna, skopiuj ją ponownie dopiero po aktualizacji. Aby zainstalować lub zmienić zegar, skopiuj jego obrazy i konfigurację.
:::

## Krok 2 · Skopiuj na Kindle

Podłącz Kindle przez USB. Otwórz folder rozpakowanego ZIP lub folder wynikowy generowania. Znajdziesz tam oba foldery do skopiowania.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    pl-PL/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Skopiuj literatureclock.koplugin do koreader/plugins/ na Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

## Krok 3 · Otwórz KOReader

Wysuń Kindle z komputera. Otwórz KOReader z ekranu głównego Kindle. Jeśli używasz KUAL, wybierz KOReader. Jeśli był otwarty podczas kopiowania, zamknij go i otwórz ponownie, aby wykrył wtyczkę.

## Krok 4 · Otwórz Literature Clock

W menu KOReader dotknij Literature Clock. Zegar pokazuje obraz dla aktualnego czasu Kindle. Dotknij ekranu, aby wstrzymać, wznowić lub wyjść.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu KOReader z poprzednią nazwą." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu KOReader z poprzednią nazwą.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 wyświetlający Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 wyświetlający Literature Clock.</figcaption>
</figure>

Gotowe. Zegar działa bez komputera. Poczekaj kilka minut i sprawdź, czy czas się zmienia.

<details>
<summary>Sprawdzanie i problemy</summary>

Sprawdź LiteratureClock/player.conf i obrazy w katalogu głównym Kindle oraz wtyczkę w plugins KOReader. Uruchom ponownie KOReader. Przy złej godzinie sprawdź czas urządzenia w ustawieniach Kindle. Gdy obraz staje, sprawdź uśpienie.

</details>

[Poradnik źródłowy · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)

</details>
