# Publicação no GitHub

1. Crie (ou abra) um repositório público com o mesmo nome exato do seu usuário do GitHub. Exemplo: se o usuário for `alice`, o repositório deve ser `alice/alice`.
2. Copie o conteúdo deste pacote para a raiz do repositório, preservando a pasta `assets/`. Se já existir um README, faça backup antes de substituí-lo.
3. Faça commit e push para a branch padrão. O `README.md` passa a ser exibido no perfil.

## Versões

- `README.md`: inglês, tema automático (preferência de cor do navegador).
- `README.pt-BR.md`: português, tema automático.
- `README.en.light.md`, `README.en.dark.md`, `README.pt-BR.light.md`, `README.pt-BR.dark.md`: combinações manuais.
- O menu de navegação usa links Markdown. Seleções manuais abrem o arquivo correspondente no repositório, não alteram o tema global do GitHub.
- O Playground usa GIFs locais em loop, sem JS, serviços de terceiros ou execução de comandos. Existe uma alternativa estática PNG e seleção de movimento reduzido via `picture` quando suportada pelo renderizador. A preferência de tema configurada no GitHub pode divergir da preferência de cor do navegador; nesse caso, use os links manuais.
- O conteúdo do perfil é SVG vetorial e há uma versão textual expansível para leitura e acessibilidade. Em telas estreitas o SVG inteiro é escalado; use a versão textual se necessário.

## Editar e regenerar (opcional)

Python 3.10+ e Pillow 10.1+; nenhuma dependência para publicar os arquivos já gerados.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/generate.py
python3 scripts/readmes.py
```

Edite `DATA` e `THEMES` em `scripts/generate.py` para mudar conteúdo e cores. Os scripts usam fontes locais; a aparência pode variar se a fonte monoespaçada não estiver disponível. Não há fontes distribuídas no pacote.

Referência oficial: https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github

## Verificação

SVGs e GIFs foram gerados localmente. Valide a apresentação final no perfil publicado: o GitHub pode aplicar restrições próprias ao HTML e às media queries. Os comandos são recriações visuais, não cópias dos executáveis originais.
