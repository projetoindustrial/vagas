# Dados abertos do Painel de Vagas

Identificador dos dados: 20261225-02c93736ef

Gerados a partir do mesmo banco do painel (https://projetoindustrial.github.io/vagas/). Leituras das vagas: entre 13/10/2026 e 25/12/2026. 4617 no Brasil, 43 sem local confirmado e 4285 fora do Brasil. Gerado em 2026-12-31.

| Arquivo | Conteúdo |
|---|---|
| `vagas.csv` | 8945 vagas, uma por linha (UTF-8, vírgula). Em 31/12/2026, entre as 4660 no Brasil ou sem local confirmado: 557 com prazo de inscrição vencido, 3005 com prazo futuro e 1098 sem prazo informado |
| `vagas.jsonl` | as mesmas vagas, um objeto JSON por linha, com requisitos estimados e o texto da vaga (descrição, responsabilidades, requisitos) quando lido |
| `empresas.json` | 414 cadastros (410 empresas sem duplicatas) com unidades, canais de candidatura e contagem de vagas |

Campos `nivel_estimado` e `area_estimada` vêm de palavras-chave do título e podem errar. `requisitos` (formação, ferramentas, normas, idiomas, experiência) vêm de regras de palavras-chave sobre o texto da vaga e existem só para vagas no Brasil ou sem local confirmado com detalhe lido. Fonte de cada vaga: página pública de carreiras da empresa (`url_oficial`). Projeto independente, sem vínculo com as empresas.
