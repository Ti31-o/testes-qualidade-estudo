# Relatório de bug — exemplo fictício de estudo

Exemplo montado para praticar a documentação de falhas (esperado × obtido,
passos para reproduzir). Não é um bug real de um sistema em produção.

- **Título**: Contagem negativa é aceita e gera status "faltando" sem erro
- **Severidade**: média — aceita dado impossível e mascara erro de digitação
- **Ambiente**: função `conferir_sku`, versão de estudo, Python 3.12
- **Pré-condição**: nenhuma

## Passos para reproduzir

1. Chamar `conferir_sku(esperado=10, contado=-1)`.
2. Observar o retorno.

## Resultado obtido (na versão com o defeito)

`{"esperado": 10, "contado": -1, "diferenca": -11, "status": "faltando"}` —
sem nenhum erro, como se faltassem 11 paletes.

## Resultado esperado

Erro de validação: contagem de paletes não pode ser negativa.

## Evidência

Saída do console com a chamada e o retorno (num sistema real: print ou vídeo
da tela, log da requisição e o horário).

## Correção e regressão

Validação de negativo adicionada em `conferir_sku`; caso CT06 criado e
automatizado em `test_negativo_e_rejeitado`, para o defeito não voltar sem a
suíte acusar.
