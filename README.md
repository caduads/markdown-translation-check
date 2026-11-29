# Markdown Translation Check

Verifica se traduções em Markdown mantêm a estrutura de títulos e as variáveis de
template do texto de referência. Serve como uma checagem antes de publicar a
mesma peça de conteúdo em mais de um idioma.

## Uso

Com Python 3.8 ou superior, sem instalar dependências:

```sh
python3 check_translations.py pt-br.md en.md es.md
```

O primeiro arquivo é a referência. Você pode passar uma ou mais traduções.
Use arquivos UTF-8.

O verificador compara a sequência de níveis dos títulos ATX (`#` até `######`)
e conta as ocorrências de cada variável, como `{{nome}}` e `{{link.cta}}`. O
texto dos títulos pode ser traduzido e as variáveis podem mudar de posição.
Blocos de código delimitados por três ou mais crases ou tils são ignorados.

Por exemplo, uma referência com `# Olá, {{nome}}` aceita `# Hola, {{nombre}}`
somente se a variável também for renomeada na referência. Se o sistema que
preenche o template usa `nome`, a tradução deve preservar `{{nome}}`.

O comando retorna `0` quando todas as traduções passam, `1` se há diferenças e
`2` se um arquivo não pode ser lido ou a chamada é inválida.

A ferramenta verifica estrutura e variáveis. Qualidade da tradução e títulos
Setext (sublinhados com `=` ou `-`) ficam fora do escopo.
