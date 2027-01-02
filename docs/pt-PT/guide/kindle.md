# Kindle

## Relógio de texto para KOReader

Crie um relógio de texto e transfira-o para o KOReader. Não precisa de Python.

[Relógio de texto para KOReader](/en/guide/text-clock)

<details>
<summary>CLI avançada · Kindle</summary>

## Antes de começar

Precisa de um Kindle com KOReader funcional, um cabo USB de dados e um computador. Carregue o Kindle e faça uma cópia dos ficheiros.

## Passo 1 · Obter as imagens

[CLI avançada](/pt-PT/guide/cli) · [Transferir relógios](/pt-PT/guide/releases)

::: info
Se o complemento já está atualizado, volte a copiá-lo apenas quando houver uma atualização. Para instalar ou alterar um relógio, copie as imagens e a configuração.
:::

## Passo 2 · Copiar para o Kindle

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

## Passo 3 · Abrir o KOReader

Ejete o Kindle do computador. Abra o KOReader no ecrã inicial do Kindle. Se usar KUAL, selecione KOReader. Se já estava aberto durante a cópia, feche-o e volte a abri-lo para detetar o plugin.

## Passo 4 · Abrir Literature Clock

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

</details>
