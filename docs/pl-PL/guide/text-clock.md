# Zegar tekstowy dla KOReadera

Zaprojektuj i pobierz zegar tekstowy dla KOReadera. Python nie jest potrzebny.

W [projektancie zegara](/pl-PL/design-your-clock) wybierz „Text for KOReader”, skonfiguruj zegar i pobierz go. Możesz pobrać zegar, wtyczkę albo oba elementy z instrukcją instalacji. Wspólny plik ZIP zawiera `LiteratureClock/` i `koreader/plugins/`.

Zegar tekstowy przechowuje cytaty w plikach JSON, które wyświetla KOReader. Przy wielu językach KOReader losuje język co minutę; w ustawieniach zegara możesz wybrać jeden na stałe. Można używać jednego lub kilku języków.

## Instalacja

Skopiuj `LiteratureClock/` do pamięci Kindle, a `literatureclock.koplugin/` do `koreader/plugins/`. Uruchom ponownie KOReader i otwórz Literature Clock. Aby zachować istniejący zegar, umieść nowy katalog w `LiteratureClock/name/`.

Aby wyświetlać wybrany zegar na ekranie uśpienia KOReadera, włącz **Clock on sleep screen** w menu głównym KOReadera. Wtyczka rysuje zegar podczas przechodzenia urządzenia w uśpienie; obraz pozostaje nieruchomy do następnego cyklu wybudzenia i uśpienia. Domyślnie używany jest pierwszy zainstalowany zegar. Otwarcie innego ustawia go jako wybrany.

Opublikowane pakiety tekstowe zawierają `LiteratureClock/`. Pobierz również osobną wtyczkę KOReader.
