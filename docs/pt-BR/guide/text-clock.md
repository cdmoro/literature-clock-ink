# Relógio de texto para KOReader

Crie e baixe um relógio de texto para o KOReader. Não precisa de Python.

No [designer de relógio](/pt-BR/design-your-clock), escolha “Text for KOReader”, configure o relógio e baixe. Você pode baixar o relógio, o plugin ou ambos com instruções de instalação. O ZIP combinado contém `LiteratureClock/` e `koreader/plugins/`.

O relógio de texto armazena as citações em arquivos JSON, que o KOReader exibe. Com vários idiomas, o KOReader escolhe um idioma aleatoriamente a cada minuto; você pode fixar um idioma nos controles do relógio. É possível usar um idioma ou vários.

## Instalação

Copie `LiteratureClock/` para o armazenamento do Kindle e `literatureclock.koplugin/` para `koreader/plugins/`. Reinicie o KOReader e abra Literature Clock. Para manter um relógio existente, coloque o novo catálogo em `LiteratureClock/name/`.

Para mostrar o relógio selecionado na tela de repouso do KOReader, ative **Clock on sleep screen** no menu principal do KOReader. O plugin desenha o relógio quando o dispositivo entra em repouso; a imagem fica parada até o próximo ciclo de despertar e repousar. O primeiro relógio instalado é usado até você abrir outro, que passa a ser o selecionado.

Os pacotes de texto publicados incluem `LiteratureClock/`. Baixe também o plugin separado do KOReader.
