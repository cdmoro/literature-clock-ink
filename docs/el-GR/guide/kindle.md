# Kindle

## Πριν ξεκινήσετε

Χρειάζεστε Kindle με λειτουργικό KOReader, καλώδιο USB δεδομένων και υπολογιστή με το έργο. Φορτίστε το Kindle και κρατήστε αντίγραφα.

## Βήμα 1 · Επιλογή εικόνων

[Πρώτα βήματα](/el-GR/guide/start)

Ετοιμάστε Python και εξαρτήσεις σύμφωνα με τα πρώτα βήματα. Επιλέξτε το προφίλ μοντέλου. Για Paperwhite 2 ή 3 αλλάξτε το paperwhite-1 σε paperwhite-2 ή paperwhite-3. Η πλήρης δημιουργία παράγει 1.440 εικόνες ανά γλώσσα. Ελέγξτε τον ελεύθερο χώρο.

Συνήθεις αναλύσεις

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Σχεδίαση ρολογιού](/el-GR/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales el-GR
```

[Προεπισκόπηση Python](/el-GR/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales el-GR --out LiteraryClock
```

## Βήμα 2 · Αντιγραφή στο Kindle

Συνδέστε το Kindle με USB και ανοίξτε την αποθήκευση.

Αντιγράψτε το LiteraryClock στη ρίζα του Kindle. Το αρχείο πρέπει να είναι στο /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    el-GR/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Χειρισμός αφής με KOReader

Αντιγράψτε το literaryclock.koplugin απευθείας στον φάκελο plugins του KOReader. Εξαγάγετε το Kindle και επανεκκινήστε το KOReader. Επιλέξτε Literature Clock στο μενού. Αγγίξτε την οθόνη για παύση, συνέχεια ή έξοδο. Το KUAL ανοίγει το KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Μενού KOReader με το προηγούμενο όνομα." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Μενού KOReader με το προηγούμενο όνομα.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Καθημερινή χρήση

Ανοίξτε το Literature Clock από το μενού KOReader. Το πρόσθετο επιλέγει εικόνα βάσει της ώρας Kindle και την ενημερώνει κάθε λεπτό όσο είναι ενεργό. Αγγίξτε για παύση, συνέχεια ή έξοδο. Ο υπολογιστής μπορεί να αποσυνδεθεί. Η αναστολή μπορεί να διακόψει τις ενημερώσεις. Ελέγξτε αν αλλάζει το λεπτό.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 με το Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 με το Literature Clock.</figcaption>
</figure>

## Διατήρηση του Kindle σε εγρήγορση

Στο KOReader ανοίξτε Εργαλεία (🔧) → Περισσότερα εργαλεία → Keep alive. Πατήστε Stay alive για να μείνει ξύπνιο μετά το μήνυμα. Μετά ανοίξτε Literature Clock. Για κανονική αναστολή ανοίξτε Keep alive και επιλέξτε Close. Καταναλώνει περισσότερη μπαταρία. Αν το KOReader κλείσει απρόσμενα, ανοίξτε Keep alive και πατήστε Close. Ελέγξτε ότι η ώρα προχωρά χωρίς άγγιγμα.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Ανοίξτε More tools στην καρτέλα εργαλείων." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Ανοίξτε More tools στην καρτέλα εργαλείων.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Το Keep alive είναι ενεργό στο μενού εργαλείων." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Το Keep alive είναι ενεργό στο μενού εργαλείων.</figcaption>
</figure>

## Προσαρμογή γλωσσών

Δημιουργήστε άλλη συλλογή με rotate για εναλλαγή γλωσσών. Διατηρήστε το όνομα LiteraryClock στο Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Έλεγχος και επίλυση προβλημάτων

Ελέγξτε το LiteraryClock/player.conf και τις εικόνες στη ρίζα Kindle και το πρόσθετο στα plugins του KOReader. Επανεκκινήστε το KOReader. Για λάθος ώρα ελέγξτε την ώρα συσκευής στις ρυθμίσεις Kindle. Αν η εικόνα παγώσει ελέγξτε την αναστολή.

[Οδηγός αναφοράς · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
