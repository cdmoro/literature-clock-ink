# Opções de linha de comando

Esta página explica as opções do clock.py. Mantenha os nomes e valores das opções como estão no terminal.

```sh
python3 clock.py generate --locales pt-BR
```

## Tela e layout

`--device` escolhe um perfil de tela (liste-os com `devices`). `--layout vertical|horizontal` define a orientação; `--width` e `--height` definem dimensões personalizadas. `--body-align auto|left|center|right` alinha a citação e `--font-weight regular|bold` define a espessura. `--header` escolhe o conteúdo do cabeçalho; `--header-text` define texto personalizado com `{{time}}`, `{{locale}}`, `{{language}}`; `--header-align` define o alinhamento. `--attribution` e `--attribution-align` controlam título e autor.

## Fontes

Use `--font serif|sans|monospace`, `--google-font` com o nome de uma família do Google Fonts ou `--local-font` com o caminho de um arquivo TTF/OTF local. As duas opções de fonte personalizada são excludentes. A primeira transferência do Google Fonts precisa de conexão com a internet.

## Fundo, borda e cores

`--background-style` escolhe um fundo integrado (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` usa uma imagem local PNG, JPEG ou WebP (até 10 MB e 25 megapixels). `--border` escolhe a borda. `--theme light|dark` e `--display mono|color` definem a paleta; `--text-color`, `--highlight-color` e `--background-color` definem cores personalizadas.

## Idiomas e geração

`--locales` aceita um ou mais códigos de idioma ou `all`; `--mode single|fixed|rotate` escolhe um idioma fixo ou rotação. `--out` define a pasta de saída e `--clock-name` o nome do relógio. `--overwrite` substitui imagens existentes. `--no-review` ignora a revisão da amostra. Passe `--include-unsafe` e `--config` antes do subcomando.

Se `--locales` for omitido e o arquivo do projeto usar a seleção automática, o idioma do sistema será usado quando houver suporte; caso contrário, será usado o inglês britânico (`en-GB`).

`--footer-style` é uma opção legada de compatibilidade com designs antigos.

## Outros comandos

`sample` cria uma imagem; `preview` abre a prévia interativa (`--port` muda a porta). `export` exporta o catálogo, `frame` imprime o caminho de uma imagem, `devices` e `languages` listam perfis e idiomas, e `validate` mostra as configurações.

Opções dos subcomandos: `sample` aceita `--out` e `--time`; `preview` aceita `--port`; `export` aceita `--out`; `frame` exige `--time` e aceita `--dir`.

```sh
python3 clock.py generate --locales pt-BR
```
