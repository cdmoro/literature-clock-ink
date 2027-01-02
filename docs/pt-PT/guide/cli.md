# Opções da linha de comandos

Esta página explica as opções do clock.py. Mantenha os nomes e valores das opções tal como são escritos no terminal.

```sh
python3 clock.py generate --locales pt-PT
```

## Ecrã e disposição

`--device` escolhe um perfil de ecrã (liste-os com `devices`). `--layout vertical|horizontal` define a orientação; `--width` e `--height` definem dimensões personalizadas. `--body-align auto|left|center|right` alinha a citação e `--font-weight regular|bold` define a espessura. `--header` escolhe o conteúdo do cabeçalho; `--header-text` define texto personalizado com `{{time}}`, `{{locale}}`, `{{language}}`; `--header-align` define o alinhamento. `--attribution` e `--attribution-align` controlam o título e o autor.

## Tipos de letra

Use `--font serif|sans|monospace`, `--google-font` com o nome de uma família Google Fonts ou `--local-font` com o caminho para um ficheiro TTF/OTF local. As duas opções de tipo de letra personalizado são exclusivas. A primeira transferência do Google Fonts requer ligação à Internet.

## Fundo, moldura e cores

`--background-style` escolhe um fundo integrado (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` usa uma imagem local PNG, JPEG ou WebP (até 10 MB e 25 megapíxeis). `--border` escolhe a moldura. `--theme light|dark` e `--display mono|color` definem a paleta; `--text-color`, `--highlight-color` e `--background-color` definem cores personalizadas.

## Idiomas e geração

`--locales` aceita um ou mais códigos de idioma ou `all`; `--mode single|fixed|rotate` escolhe um idioma fixo ou rotação. `--out` define a pasta de saída e `--clock-name` o nome do relógio. `--overwrite` substitui imagens existentes. `--no-review` ignora a revisão da amostra. Indique `--include-unsafe` e `--config` antes do subcomando.

Se omitir `--locales` e o ficheiro do projeto usar a seleção automática, será usada a língua do sistema se for suportada; caso contrário, será usado o inglês britânico (`en-GB`).

`--footer-style` é uma opção antiga de compatibilidade com desenhos anteriores.

## Outros comandos

`sample` cria uma imagem; `preview` abre a pré-visualização interativa (`--port` altera a porta). `export` exporta o catálogo, `frame` imprime o caminho de uma imagem, `devices` e `languages` listam perfis e idiomas, e `validate` mostra as definições.

Opções dos subcomandos: `sample` aceita `--out` e `--time`; `preview` aceita `--port`; `export` aceita `--out`; `frame` requer `--time` e aceita `--dir`.

```sh
python3 clock.py generate --locales pt-PT
```
