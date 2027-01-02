# E-reader

Para instalar o Literature Clock num leitor digital, o relógio utiliza um plugin do KOReader. Precisa de um dispositivo com KOReader instalado e funcional, como Kindle, Kobo ou PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Relógio de texto para KOReader

Crie um relógio de texto e transfira-o para o KOReader. Não precisa de Python.

[Relógio de texto para KOReader](/en/guide/text-clock)

## Exemplo de instalação no Kindle

Este exemplo foi testado num Kindle. O plugin utiliza /mnt/us/LiteratureClock. O caminho e a suspensão ainda precisam de ser adaptados e validados no Kobo e PocketBook.

[Kindle](/pt-PT/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>CLI avançada</summary>

## Instalar vários relógios

Um complemento permite escolher relógios diferentes no KOReader. Cada relógio tem imagens e configuração próprias.

1. Gere cada relógio com um --clock-name diferente. Pode usar a mesma pasta de saída.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Copie LiteratureClock para o Kindle e una o conteúdo à pasta existente. Os relógios já estão em LiteratureClock/clocks.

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

3. O KOReader substitui hífenes e sublinhados do nome da pasta por espaços. english_dark aparece como english dark.

4. Abra KOReader → Literature Clock e escolha um relógio. Um player.conf válido diretamente em LiteratureClock também aparece como relógio predefinido.


</details>
