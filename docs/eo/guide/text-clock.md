# Teksta horloĝo por KOReader

Desegnu kaj elŝutu tekstan horloĝon por KOReader. Python ne necesas.

En la [horloĝa dezajnilo](/eo/design-your-clock), elektu “Text for KOReader”, agordu la horloĝon kaj elŝutu ĝin. Vi povas elŝuti la horloĝon, la kromprogramon aŭ ambaŭ kun instalinstrukcioj. La kunigita ZIP enhavas `LiteratureClock/` kaj `koreader/plugins/`.

La teksta horloĝo konservas citaĵojn en JSON-dosieroj, kiujn KOReader bildigas. Kun pluraj lingvoj, KOReader elektas lingvon hazarde ĉiun minuton; en la horloĝaj kontroloj vi povas elekti fiksan lingvon. Eblas uzi unu aŭ plurajn lingvojn.

## Instalado

Kopiu `LiteratureClock/` al la Kindle-stokado kaj `literatureclock.koplugin/` al `koreader/plugins/`. Restartigu KOReader kaj malfermu Literature Clock. Por konservi ekzistantan horloĝon, metu la novan katalogon en `LiteratureClock/name/`.

Por montri la elektitan horloĝon sur la dorma ekrano de KOReader, ŝaltu **Clock on sleep screen** en la ĉefa menuo de KOReader. La kromprogramo bildigas la horloĝon kiam la aparato endormiĝas; la bildo restas senŝanĝa ĝis la sekva vekiĝo kaj dormo. Ĝi uzas la unue instalitan horloĝon ĝis vi malfermas alian, kiu tiam iĝas elektita.

Publikigitaj tekstaj pakaĵoj enhavas `LiteratureClock/`. Elŝutu ankaŭ la apartan kromprogramon de KOReader.
