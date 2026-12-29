# Kindle

## Antes de começar

Você precisa de um Kindle com KOReader instalado e funcionando, cabo USB de dados e computador com o projeto. Carregue o Kindle e faça backup dos arquivos.

## Passo 1 · Escolher imagens

[Primeiros passos](/pt-BR/guide/start)

Prepare Python e as dependências seguindo os primeiros passos. Escolha o perfil do modelo. Para Paperwhite 2 ou 3, troque paperwhite-1 por paperwhite-2 ou paperwhite-3. A geração completa cria 1.440 imagens por idioma. Confira o espaço livre.

Resoluções comuns

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Criar relógio](/pt-BR/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales pt-BR
```

[Prévia Python](/pt-BR/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales pt-BR --out LiteraryClock
```

## Passo 2 · Copiar para o Kindle

Conecte o Kindle por USB e abra o armazenamento.

Copie LiteraryClock para a raiz do Kindle. O arquivo deve ficar em /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    pt-BR/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Controles de toque com KOReader

Copie literaryclock.koplugin diretamente para a pasta plugins do KOReader. Ejete o Kindle e reinicie o KOReader. Escolha Literature Clock no menu. Toque na tela para pausar, retomar ou sair. KUAL pode abrir o KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu do KOReader com o nome anterior." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu do KOReader com o nome anterior.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Uso diário

Abra Literature Clock no menu do KOReader. O plugin escolhe a imagem pela hora do Kindle e a atualiza a cada minuto enquanto está ativo. Toque para pausar, retomar ou sair. O computador pode ficar desconectado. A suspensão pode interromper as atualizações. Confira se o minuto muda.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 exibindo Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 exibindo Literature Clock.</figcaption>
</figure>

## Manter o Kindle acordado

No KOReader abra Ferramentas (🔧) → Mais ferramentas → Keep alive. Toque em Stay alive para manter o Kindle acordado após fechar o aviso. Depois abra Literature Clock. Para voltar à suspensão normal, abra Keep alive e escolha Close. Isso consome mais bateria. Se o KOReader terminar inesperadamente, abra Keep alive e toque em Close. Confira se a hora avança sem tocar na tela.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Abra More tools na aba de ferramentas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Abra More tools na aba de ferramentas.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive ativado no menu de ferramentas." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive ativado no menu de ferramentas.</figcaption>
</figure>

## Personalizar idiomas

Gere outra coleção com rotate para alternar idiomas. Mantenha o nome LiteraryClock no Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Verificar e resolver problemas

Confira LiteraryClock/player.conf e as imagens na raiz do Kindle e o plugin nos plugins do KOReader. Reinicie o KOReader. Se a hora estiver errada, confira a hora do dispositivo nas configurações do Kindle. Se a imagem congelar, confira a suspensão.

[Tutorial de referência · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
