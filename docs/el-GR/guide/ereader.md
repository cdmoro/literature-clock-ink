# E-reader

Για την εγκατάσταση του Literature Clock σε ηλεκτρονικό αναγνώστη, το ρολόι χρησιμοποιεί πρόσθετο KOReader. Χρειάζεσαι συσκευή με εγκατεστημένο και λειτουργικό KOReader, όπως Kindle, Kobo ή PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Παράδειγμα εγκατάστασης σε Kindle

Το παράδειγμα δοκιμάστηκε σε Kindle. Το πρόσθετο χρησιμοποιεί /mnt/us/LiteratureClock. Η διαδρομή και η αναστολή χρειάζονται προσαρμογή και έλεγχο σε Kobo και PocketBook.

### Πριν ξεκινήσετε

Χρειάζεστε Kindle με λειτουργικό KOReader, καλώδιο USB δεδομένων και υπολογιστή. Φορτίστε το Kindle και κρατήστε αντίγραφα αρχείων.

### Βήμα 1 · Λήψη εικόνων

Επιλέξτε σχεδιασμό ρολογιού για τη συλλογή σας ή λήψη εικόνων για βασικό πακέτο. Όταν έχετε τους φακέλους LiteratureClock και literatureclock.koplugin, συνεχίστε στο βήμα 2.

- [Σχεδίαση ρολογιού](/el-GR/design-your-clock)
- [Λήψη εικόνων](/el-GR/guide/releases)

::: info
Αν το πρόσθετο είναι ενημερωμένο, αντέγραψέ το ξανά μόνο σε ενημέρωση. Για εγκατάσταση ή αλλαγή ρολογιού αντέγραψε τις εικόνες και τις ρυθμίσεις του.
:::

### Βήμα 2 · Αντιγραφή στο Kindle

Συνδέστε το Kindle μέσω USB. Ανοίξτε τον αποσυμπιεσμένο φάκελο ZIP ή τον φάκελο εξόδου δημιουργίας. Εκεί βρίσκονται οι δύο φάκελοι προς αντιγραφή.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    el-GR/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Αντέγραψε το literatureclock.koplugin στο koreader/plugins/ του Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### Βήμα 3 · Άνοιγμα KOReader

Εξαγάγετε το Kindle από τον υπολογιστή. Ανοίξτε το KOReader από την αρχική οθόνη του Kindle. Αν χρησιμοποιείτε KUAL, επιλέξτε KOReader εκεί. Αν ήταν ανοιχτό κατά την αντιγραφή, κλείστε και ανοίξτε το ξανά.

### Βήμα 4 · Διατήρηση του Kindle σε εγρήγορση

Στο KOReader ανοίξτε Εργαλεία (🔧) → Περισσότερα εργαλεία → Keep alive. Πατήστε Stay alive για να μείνει ξύπνιο μετά το μήνυμα. Για κανονική αναστολή ανοίξτε Keep alive και επιλέξτε Close. Καταναλώνει περισσότερη μπαταρία. Αν το KOReader κλείσει απρόσμενα, ανοίξτε Keep alive και πατήστε Close. Ελέγξτε ότι η ώρα προχωρά χωρίς άγγιγμα.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Ανοίξτε More tools στην καρτέλα εργαλείων." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Ανοίξτε More tools στην καρτέλα εργαλείων.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Το Keep alive είναι ενεργό στο μενού εργαλείων." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Το Keep alive είναι ενεργό στο μενού εργαλείων.</figcaption>
</figure>

### Βήμα 5 · Άνοιγμα Literature Clock

Στο μενού KOReader αγγίξτε Literature Clock. Το ρολόι δείχνει την εικόνα για την τρέχουσα ώρα Kindle. Αγγίξτε την οθόνη για παύση, συνέχεια ή έξοδο.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Μενού KOReader με το προηγούμενο όνομα." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Μενού KOReader με το προηγούμενο όνομα.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 με το Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 με το Literature Clock.</figcaption>
</figure>

Έτοιμο. Το ρολόι λειτουργεί χωρίς υπολογιστή. Περιμένετε λίγα λεπτά και ελέγξτε ότι η ώρα προχωρά.

<details>
<summary>Έλεγχος και επίλυση προβλημάτων</summary>

Ελέγξτε το LiteratureClock/player.conf και τις εικόνες στη ρίζα Kindle και το πρόσθετο στα plugins του KOReader. Επανεκκινήστε το KOReader. Για λάθος ώρα ελέγξτε την ώρα συσκευής στις ρυθμίσεις Kindle. Αν η εικόνα παγώσει ελέγξτε την αναστολή.

</details>

[Οδηγός αναφοράς · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

## Εγκατάσταση πολλών ρολογιών

Ένα πρόσθετο επιτρέπει επιλογή ρολογιών στο KOReader. Κάθε ρολόι έχει δικές του εικόνες και ρυθμίσεις.

1. Δημιούργησε κάθε ρολόι με διαφορετικό --clock-name. Μπορείς να χρησιμοποιήσεις τον ίδιο φάκελο εξόδου.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Αντέγραψε το LiteratureClock στο Kindle και συγχώνευσε τα περιεχόμενα με τον υπάρχοντα φάκελο. Τα ρολόγια βρίσκονται ήδη στο LiteratureClock/clocks.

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

3. Το KOReader αντικαθιστά παύλες και κάτω παύλες στο όνομα φακέλου με κενά. Το english_dark εμφανίζεται ως english dark.

4. Άνοιξε KOReader → Literature Clock και επίλεξε ρολόι. Έγκυρο player.conf απευθείας στο LiteratureClock εμφανίζεται και ως προεπιλογή.

