# Dados abertos do Painel de Vagas

Gerados do mesmo banco do painel (https://projetoindustrial.github.io/vagas/). Leituras de 13/10 a 21/12/2026; 2205 vagas no Brasil (2070 confirmadas e 135 prováveis), a mesma lista do painel. Os arquivos trazem ainda 1181 vagas fora do Brasil ou sem local, 3386 linhas no total.

- `vagas.csv`: uma vaga por linha (UTF-8, vírgula).
- `vagas.jsonl`: as mesmas vagas, com requisitos estimados e texto quando lido (Brasil).
- `empresas.json`: empresas, unidades e canais; as contagens dele podem ser de uma leitura anterior.

`nivel_estimado`, `area_estimada` e `requisitos` vêm de palavras-chave e podem errar.
