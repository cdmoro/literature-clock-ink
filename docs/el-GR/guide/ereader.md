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

## Ρολόι κειμένου για KOReader

Σχεδιάστε και κατεβάστε ένα ρολόι κειμένου για το KOReader. Δεν χρειάζεται Python.

[Ρολόι κειμένου για KOReader](/en/guide/text-clock)

## Παράδειγμα εγκατάστασης σε Kindle

Το παράδειγμα δοκιμάστηκε σε Kindle. Το πρόσθετο χρησιμοποιεί /mnt/us/LiteratureClock. Η διαδρομή και η αναστολή χρειάζονται προσαρμογή και έλεγχο σε Kobo και PocketBook.

[Kindle](/el-GR/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>Προηγμένες επιλογές CLI</summary>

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


</details>
