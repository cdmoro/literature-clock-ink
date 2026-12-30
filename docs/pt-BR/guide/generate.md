# Gerar imagens

## Gerar com o design básico

Para gerar as imagens com o design padrão, execute este comando na pasta do projeto. Ele cria uma imagem por minuto no idioma escolhido dentro de images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales pt-BR
```

## Opcional · Personalizar o design

[Criar relógio](/pt-BR/design-your-clock)

Escolha um design no showcase e copie o comando. Uma imagem é gerada por minuto e idioma.

<a id="python-preview"></a>

## Prévia Python

A prévia Python mostra o PNG com as fontes instaladas no computador. Confira antes de gerar toda a coleção.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
