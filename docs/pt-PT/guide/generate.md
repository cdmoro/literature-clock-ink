# Gerar imagens

## Gerar com o design base

Para gerar as imagens com o design predefinido, execute este comando na pasta do projeto. Cria uma imagem por minuto no idioma indicado em images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales pt-PT
```

## Opções avançadas da CLI

Este guia avançado explica como gerar relógios com imagens no terminal. Para o uso habitual, crie e transfira um relógio de texto pela web.

[CLI](/pt-PT/guide/cli)

<a id="interactive-preview"></a>

## Pré-visualização interativa local

Além da amostra rápida de `generate`, `python3 clock.py preview` abre uma pré-visualização interativa local para experimentar definições e ver o PNG real.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
