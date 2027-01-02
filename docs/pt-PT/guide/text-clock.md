# Relógio de texto para KOReader

Crie e transfira um relógio de texto para o KOReader. Não precisa de Python.

No [designer de relógios](/pt-PT/design-your-clock), escolha “Text for KOReader”, configure o relógio e transfira-o. Pode transferir o relógio, o plugin ou ambos com instruções de instalação. O ZIP conjunto inclui `LiteratureClock/` e `koreader/plugins/`.

O relógio de texto guarda as citações em ficheiros JSON, que o KOReader apresenta. Com vários idiomas, o KOReader escolhe um idioma aleatoriamente a cada minuto; pode fixar um idioma nos controlos do relógio. Pode usar um ou vários idiomas.

## Instalação

Copie `LiteratureClock/` para o armazenamento do Kindle e `literatureclock.koplugin/` para `koreader/plugins/`. Reinicie o KOReader e abra Literature Clock. Para manter um relógio existente, coloque o novo catálogo em `LiteratureClock/name/`.

Para mostrar o relógio selecionado no ecrã de suspensão do KOReader, ative **Clock on sleep screen** no menu principal do KOReader. O plugin desenha o relógio quando o dispositivo entra em suspensão; a imagem fica parada até ao ciclo seguinte de despertar e suspensão. É usado o primeiro relógio instalado até abrir outro, que passa a ser o selecionado.

Os pacotes de texto publicados incluem `LiteratureClock/`. Transfira também o plugin separado do KOReader.
