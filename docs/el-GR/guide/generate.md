# Δημιουργία εικόνων

## Δημιουργία με το βασικό σχέδιο

Για εικόνες με το προεπιλεγμένο σχέδιο, εκτελέστε αυτή την εντολή στον φάκελο του έργου. Δημιουργεί μία εικόνα ανά λεπτό για τη γλώσσα στο images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales el-GR
```

## Προηγμένες επιλογές CLI

Αυτός ο προχωρημένος οδηγός εξηγεί τη δημιουργία ρολογιών εικόνας από τερματικό. Για καθημερινή χρήση, σχεδιάστε και κατεβάστε ρολόι κειμένου στον ιστό.

[CLI](/el-GR/guide/cli)

<a id="interactive-preview"></a>

## Διαδραστική τοπική προεπισκόπηση

Εκτός από το γρήγορο δείγμα του `generate`, το `python3 clock.py preview` ανοίγει μια διαδραστική τοπική προεπισκόπηση για δοκιμή ρυθμίσεων και προβολή του πραγματικού PNG.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
