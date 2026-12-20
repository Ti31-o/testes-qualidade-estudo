# Plano e casos de teste — conferência de recebimento (estudo)

Projeto de estudo com dados 100% fictícios. Não é experiência profissional em QA.

## Escopo

Regra de conferência de paletes por SKU (cada SKU é um produto diferente e é
contado separado) e uma API simulada com as rotas `GET /saude` e
`POST /conferencias`.

## Níveis e tipos exercitados

- **Unitário**: `conferir_sku` isolada — igualdade, falta, sobra, zero,
  negativo, texto e booleano como entrada inválida.
- **Integração**: `conferir_visita` juntando vários SKUs sem misturar as
  contagens; SKU duplicado e visita vazia rejeitados.
- **Sistema/API**: status HTTP 200, 201, 400, 404 e 405 e o corpo da resposta.
- **Funcional**: os casos abaixo, escritos como um testador manual executaria.
- **Regressão**: a suíte inteira roda com um comando antes de qualquer mudança
  (`python3 -m unittest discover -s tests -v`); se um caso antigo quebrar, a
  suíte acusa.
- **Fumaça (smoke)**: `GET /saude` respondendo 200 é a checagem rápida de que
  o sistema subiu.
- **Exploratório**: charter de 30 minutos — "explorar entradas estranhas na
  conferência (números enormes, SKU com espaços, lista gigante) para descobrir
  onde a validação falha".
- **SQL básico**: `SELECT` com `JOIN` e `WHERE` para listar só os SKUs
  divergentes, sobre base fictícia em memória.

## Casos de teste funcionais (manual)

| ID | Cenário | Passos | Resultado esperado |
|----|---------|--------|--------------------|
| CT01 | Contagem igual | Esperado 10, contado 10 | Status "ok", diferença 0 |
| CT02 | Falta de paletes | Esperado 10, contado 8 | Status "faltando", diferença -2 |
| CT03 | Sobra de paletes | Esperado 10, contado 12 | Status "sobrando", diferença +2 |
| CT04 | Dois SKUs, um divergente | A: 5/5, B: 5/3 | Visita não ok, 1 SKU divergente, A continua "ok" |
| CT05 | SKU duplicado | Mesmo SKU duas vezes na visita | Erro de validação, nada é conferido |
| CT06 | Contagem negativa | Contado -1 | Erro de validação |
| CT07 | API saudável | `GET /saude` | 200 com `{"status": "ok"}` |
| CT08 | API com corpo inválido | `POST /conferencias` com contado -1 | 400 com mensagem de erro |
| CT09 | Rota inexistente | `GET /nada` | 404 |
| CT10 | Método errado | `DELETE /saude` | 405 |

Todos os casos acima têm equivalente automatizado em
`tests/test_recebimento.py` e passaram na execução registrada em
`resultados-dos-testes.txt`.
