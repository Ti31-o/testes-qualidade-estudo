# Qualidade de software — projeto de estudo

Estudo honesto de fundamentos de testes, com dados 100% fictícios, mirando os
requisitos de uma vaga júnior de Analista de Testes: ciclo de vida e níveis de
teste (unitário, integração, sistema), tipos (funcional, regressão, fumaça,
exploratório), documentação de falhas, SQL básico e testes de API.

Não é experiência profissional em QA, Postman ou automação — é o primeiro
contato organizado com a área, feito para aprender e poder mostrar.

## O que tem aqui

- `recebimento.py` — regra fictícia de conferência de paletes por SKU (cada
  SKU contado separado) e a primeira versão da API, simulada em função
  Python, mantida para comparar com o servidor real.
- `servidor.py` — servidor HTTP de verdade (biblioteca padrão do Python,
  `http.server`, nada para instalar) expondo `GET /saude` e
  `POST /conferencias` com status e corpo JSON reais. Nasceu de um comentário
  de um QA no LinkedIn sugerindo sair da API simulada para teste de API real.
- `tests/test_recebimento.py` — 16 testes com `unittest`: unitários,
  integração, API e SQL básico (`SELECT`/`WHERE`/`JOIN` em base fictícia).
- `tests/test_api_http.py` — 6 testes que sobem o servidor numa porta livre
  e fazem pedidos HTTP reais com `urllib`: 200, 201, 400 (SKU duplicado e
  contagem negativa), 404 e 405.
- `docs/plano-e-casos-de-teste.md` — plano de teste e 10 casos funcionais
  escritos como execução manual, todos com equivalente automatizado.
- `docs/relatorio-de-bug-exemplo.md` — exemplo fictício de relatório de bug:
  esperado × obtido, passos para reproduzir, evidência e regressão.
- `postman/conferencia-api.postman_collection.json` — coleção pronta para
  importar no Postman (`baseUrl` = `http://localhost:8000`), com scripts de
  teste de status e corpo. Ainda não executada no Postman; os mesmos
  cenários rodam hoje nos testes Python contra o servidor real.
- `resultados-dos-testes.txt` — saída real da última execução da suíte
  (22 testes, todos passando).

## Como rodar

```bash
python3 -m unittest discover -s tests -v   # os 22 testes
python3 servidor.py                        # API em http://localhost:8000
```

## Limites honestos

- O servidor é de estudo, local e sem autenticação nem banco de dados.
- A coleção do Postman está preparada, não executada na ferramenta.
- Cypress/Playwright/Selenium ainda não entraram; o próximo passo natural é
  automatizar um fluxo de tela simples com Playwright.
- Nenhum dado real de empresa foi usado; SKUs e contagens são inventados.
