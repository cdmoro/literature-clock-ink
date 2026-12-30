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

## Exemplo de instalação no Kindle

Este exemplo foi testado num Kindle. O plugin utiliza /mnt/us/LiteratureClock. O caminho e a suspensão ainda precisam de ser adaptados e validados no Kobo e PocketBook.

### Antes de começar

Precisa de um Kindle com KOReader funcional, um cabo USB de dados e um computador. Carregue o Kindle e faça uma cópia dos ficheiros.

### Passo 1 · Obter as imagens

Escolha Criar relógio para criar a coleção ou Transferir imagens para usar um pacote básico. Com as pastas LiteratureClock e literatureclock.koplugin, avance para o passo 2.

- [Criar relógio](/pt-PT/design-your-clock)
- [Descarregar imagens](/pt-PT/guide/releases)

::: info
Se o complemento já está atualizado, volte a copiá-lo apenas quando houver uma atualização. Para instalar ou alterar um relógio, copie as imagens e a configuração.
:::

### Passo 2 · Copiar para o Kindle

Ligue o Kindle por USB. Abra a pasta do ZIP extraído ou a pasta de saída da geração. As duas pastas a copiar estão lá.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    pt-PT/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Copie literatureclock.koplugin para koreader/plugins/ no Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### Passo 3 · Abrir o KOReader

Ejete o Kindle do computador. Abra o KOReader no ecrã inicial do Kindle. Se usar KUAL, selecione KOReader. Se já estava aberto durante a cópia, feche-o e volte a abri-lo para detetar o plugin.

### Passo 4 · Manter o Kindle acordado

No KOReader abra Ferramentas (🔧) → Mais ferramentas → Keep alive. Toque em Stay alive para manter o Kindle acordado após fechar o aviso. Para repor a suspensão normal, abra Keep alive e escolha Close. Isto consome mais bateria. Se o KOReader terminar inesperadamente, abra Keep alive e toque em Close. Verifique se a hora avança sem tocar no ecrã.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Abra More tools no separador de ferramentas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Abra More tools no separador de ferramentas.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive ativo no menu de ferramentas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive ativo no menu de ferramentas.</figcaption>
</figure>

### Passo 5 · Abrir Literature Clock

No menu do KOReader toque em Literature Clock. O relógio mostra a imagem da hora atual do Kindle. Toque no ecrã para pausar, retomar ou sair.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu do KOReader com o nome anterior." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu do KOReader com o nome anterior.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 a apresentar Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 a apresentar Literature Clock.</figcaption>
</figure>

Concluído. O relógio funciona sem computador ligado. Aguarde alguns minutos e verifique se a hora avança.

<details>
<summary>Verificar e resolver problemas</summary>

Verifique LiteratureClock/player.conf e as imagens na raiz do Kindle e o plugin nos plugins do KOReader. Reinicie o KOReader. Se a hora estiver errada, verifique a hora do dispositivo nas definições Kindle. Se a imagem parar, verifique a suspensão.

</details>

[Tutorial de referência · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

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

