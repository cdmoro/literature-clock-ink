# E-reader

Aby zainstalować Literature Clock na czytniku, zegar korzysta z wtyczki KOReader. Potrzebujesz urządzenia z zainstalowanym i działającym KOReader, na przykład Kindle, Kobo lub PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Przykład instalacji na Kindle

Ten przykład przetestowano na Kindle. Wtyczka używa /mnt/us/LiteratureClock. Ścieżka i uśpienie wymagają dostosowania i sprawdzenia na Kobo i PocketBook.

### Przed rozpoczęciem

Potrzebujesz Kindle z działającym KOReader, kabla USB do danych i komputera. Naładuj Kindle i wykonaj kopię plików.

### Krok 1 · Pobierz obrazy

Wybierz projektowanie zegara, aby stworzyć kolekcję, lub pobieranie obrazów, aby użyć pakietu podstawowego. Gdy masz foldery LiteratureClock i literatureclock.koplugin, przejdź do kroku 2.

- [Zaprojektuj zegar](/pl-PL/design-your-clock)
- [Pobierz obrazy](/pl-PL/guide/releases)

::: info
Jeśli wtyczka jest aktualna, skopiuj ją ponownie dopiero po aktualizacji. Aby zainstalować lub zmienić zegar, skopiuj jego obrazy i konfigurację.
:::

### Krok 2 · Skopiuj na Kindle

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

### Krok 3 · Otwórz KOReader

Wysuń Kindle z komputera. Otwórz KOReader z ekranu głównego Kindle. Jeśli używasz KUAL, wybierz KOReader. Jeśli był otwarty podczas kopiowania, zamknij go i otwórz ponownie, aby wykrył wtyczkę.

### Krok 4 · Utrzymanie Kindle w stanie czuwania

W KOReader otwórz Narzędzia (🔧) → Więcej narzędzi → Keep alive. Dotknij Stay alive, aby Kindle pozostał aktywny po zamknięciu okna. Aby przywrócić sen, otwórz Keep alive i wybierz Close. Zużywa to więcej baterii. Jeśli KOReader zakończy się niespodziewanie, otwórz Keep alive i wybierz Close. Sprawdź, czy czas płynie bez dotykania ekranu.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Otwórz More tools w narzędziach." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Otwórz More tools w narzędziach.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive włączone w menu narzędzi." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive włączone w menu narzędzi.</figcaption>
</figure>

### Krok 5 · Otwórz Literature Clock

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


<a id="install-multiple-clocks"></a>

## Instalowanie kilku zegarów

Jedna wtyczka pozwala wybierać różne zegary w KOReader. Każdy ma własne obrazy i konfigurację.

1. Wygeneruj każdy zegar z innym --clock-name. Możesz użyć tego samego folderu wyjściowego.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Skopiuj LiteratureClock na Kindle i połącz zawartość z istniejącym folderem. Zegary są już w LiteratureClock/clocks.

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

3. KOReader zamienia łączniki i podkreślenia w nazwie folderu na spacje. english_dark będzie wyświetlane jako english dark.

4. Otwórz KOReader → Literature Clock i wybierz zegar. Poprawny player.conf bezpośrednio w LiteratureClock pojawi się też jako zegar domyślny.

