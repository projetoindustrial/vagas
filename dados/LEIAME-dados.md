# Dados abertos do Painel de Vagas

Identificador dos dados: 20261225-5ca9c68cc2

Gerados a partir do mesmo banco do painel (https://projetoindustrial.github.io/vagas/). Leituras das vagas: entre 13/10/2026 e 25/12/2026. 4577 no Brasil, 43 sem local confirmado e 4325 fora do Brasil. Gerado em 2027-01-01.

| Arquivo | Conteúdo |
|---|---|
| `vagas.csv` | 8945 vagas, uma por linha (UTF-8, vírgula). Em 01/01/2027, entre as 4620 no Brasil ou sem local confirmado: 874 com prazo de inscrição vencido, 2687 com prazo futuro e 1059 sem prazo informado |
| `vagas.jsonl` | as mesmas vagas, um objeto JSON por linha, com requisitos estimados e o texto da vaga (descrição, responsabilidades, requisitos) quando lido |
| `empresas.json` | 443 cadastros (439 empresas sem duplicatas) com unidades, canais de candidatura e contagem de vagas |

Campos `nivel_estimado` e `area_estimada` vêm de palavras-chave do título e podem errar. `requisitos` (formação, ferramentas, normas, idiomas, experiência) vêm de regras de palavras-chave sobre o texto da vaga e existem só para vagas no Brasil ou sem local confirmado com detalhe lido. Fonte de cada vaga: página pública de carreiras da empresa (`url_oficial`). Projeto independente, sem vínculo com as empresas.
