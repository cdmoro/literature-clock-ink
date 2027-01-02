# Gerar imagens

## Gerar com o design básico

Para gerar as imagens com o design padrão, execute este comando na pasta do projeto. Ele cria uma imagem por minuto no idioma escolhido dentro de images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales pt-BR
```

## Opções avançadas de CLI

Este guia avançado explica como gerar relógios com imagens pelo terminal. Para o uso comum, crie e baixe um relógio de texto pela web.

[CLI](/pt-BR/guide/cli)

<a id="interactive-preview"></a>

## Prévia interativa local

Além da amostra rápida de `generate`, `python3 clock.py preview` abre uma prévia interativa local para testar ajustes e ver o PNG real.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
