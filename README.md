# Qualidade de software — projeto de estudo

Estudo honesto de fundamentos de testes, com dados 100% fictícios, mirando os
requisitos de uma vaga júnior de Analista de Testes: ciclo de vida e níveis de
teste (unitário, integração, sistema), tipos (funcional, regressão, fumaça,
exploratório), documentação de falhas, SQL básico e primeiros testes de API.

Não é experiência profissional em QA, Postman ou automação — é o primeiro
contato organizado com a área, feito para aprender e poder mostrar.

## O que tem aqui

- `recebimento.py` — regra fictícia de conferência de paletes por SKU (cada
  SKU contado separado) e uma API simulada (`GET /saude`,
  `POST /conferencias`) que responde status HTTP sem precisar de servidor.
- `tests/test_recebimento.py` — 16 testes automatizados com `unittest`
  (biblioteca padrão do Python, nada para instalar): unitários, integração,
  API e SQL básico (`SELECT`/`WHERE`/`JOIN` em base fictícia).
- `docs/plano-e-casos-de-teste.md` — plano de teste e 10 casos funcionais
  escritos como execução manual, todos com equivalente automatizado.
- `docs/relatorio-de-bug-exemplo.md` — exemplo fictício de relatório de bug:
  esperado × obtido, passos para reproduzir, evidência e regressão.
- `postman/conferencia-api.postman_collection.json` — coleção pronta para
  importar no Postman, com scripts de teste de status e corpo. Ainda não
  executada no Postman; os mesmos cenários rodam hoje nos testes Python.
- `resultados-dos-testes.txt` — saída real da última execução da suíte.

## Como rodar

```bash
python3 -m unittest discover -s tests -v
```

## Limites honestos

- A API é simulada em função Python; não há servidor HTTP de verdade ainda.
- A coleção do Postman está preparada, não executada na ferramenta.
- Cypress/Playwright/Selenium ainda não entraram; o próximo passo natural é
  automatizar um fluxo de tela simples com Playwright.
- Nenhum dado real de empresa foi usado; SKUs e contagens são inventados.
