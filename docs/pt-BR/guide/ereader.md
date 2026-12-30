# E-reader

Para instalar o Literature Clock em um leitor digital, o relógio usa um plugin do KOReader. Você precisa de um dispositivo com KOReader instalado e funcionando, como Kindle, Kobo ou PocketBook.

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

Este exemplo foi testado em um Kindle. O plugin usa /mnt/us/LiteratureClock. O caminho e a suspensão ainda precisam ser adaptados e validados no Kobo e PocketBook.

### Antes de começar

Você precisa de um Kindle com KOReader funcionando, um cabo USB de dados e um computador. Carregue o Kindle e faça backup dos arquivos.

### Passo 1 · Obter as imagens

Escolha Projetar relógio para criar sua coleção ou Baixar imagens para usar um pacote básico. Com as pastas LiteratureClock e literatureclock.koplugin, siga para o passo 2.

- [Criar relógio](/pt-BR/design-your-clock)
- [Baixar imagens](/pt-BR/guide/releases)

::: info
Se o plugin já está atualizado, copie-o novamente apenas quando houver atualização. Para instalar ou alterar um relógio, copie suas imagens e configuração.
:::

### Passo 2 · Copiar para o Kindle

Conecte o Kindle por USB. Abra a pasta do ZIP extraído ou a pasta de saída da geração. As duas pastas a copiar estão lá.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    pt-BR/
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

Ejete o Kindle do computador. Abra o KOReader na tela inicial do Kindle. Se usar KUAL, selecione KOReader nele. Se já estava aberto durante a cópia, feche e abra novamente para detectar o plugin.

### Passo 4 · Manter o Kindle acordado

No KOReader abra Ferramentas (🔧) → Mais ferramentas → Keep alive. Toque em Stay alive para manter o Kindle acordado após fechar o aviso. Para voltar à suspensão normal, abra Keep alive e escolha Close. Isso consome mais bateria. Se o KOReader terminar inesperadamente, abra Keep alive e toque em Close. Confira se a hora avança sem tocar na tela.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Abra More tools na aba de ferramentas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Abra More tools na aba de ferramentas.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive ativado no menu de ferramentas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive ativado no menu de ferramentas.</figcaption>
</figure>

### Passo 5 · Abrir Literature Clock

No menu do KOReader, toque em Literature Clock. O relógio mostra a imagem da hora atual do Kindle. Toque na tela para pausar, retomar ou sair.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu do KOReader com o nome anterior." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu do KOReader com o nome anterior.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 exibindo Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 exibindo Literature Clock.</figcaption>
</figure>

Pronto. O relógio funciona sem o computador conectado. Aguarde alguns minutos e confira se a hora avança.

<details>
<summary>Verificar e resolver problemas</summary>

Confira LiteratureClock/player.conf e as imagens na raiz do Kindle e o plugin nos plugins do KOReader. Reinicie o KOReader. Se a hora estiver errada, confira a hora do dispositivo nas configurações do Kindle. Se a imagem congelar, confira a suspensão.

</details>

[Tutorial de referência · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

## Instalar vários relógios

Um único plugin permite escolher relógios diferentes no KOReader. Cada relógio tem imagens e configuração próprias.

1. Gere cada relógio com um --clock-name diferente. Você pode usar a mesma pasta de saída.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Copie LiteratureClock para o Kindle e mescle com a pasta existente. Os relógios já estão em LiteratureClock/clocks.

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

3. O KOReader troca hífens e sublinhados do nome da pasta por espaços. english_dark aparece como english dark.

4. Abra KOReader → Literature Clock e escolha um relógio. Um player.conf válido diretamente em LiteratureClock também aparece como relógio padrão.

