"""Regras fictícias de conferência de recebimento, usadas só para estudo de QA.

Cada SKU é um produto diferente: contagens nunca são somadas entre SKUs.
"""


def conferir_sku(esperado, contado):
    """Compara paletes esperados e contados de um único SKU."""
    for nome, valor in (("esperado", esperado), ("contado", contado)):
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError(f"{nome} deve ser um número inteiro")
        if valor < 0:
            raise ValueError(f"{nome} não pode ser negativo")
    diferenca = contado - esperado
    if diferenca == 0:
        status = "ok"
    elif diferenca < 0:
        status = "faltando"
    else:
        status = "sobrando"
    return {"esperado": esperado, "contado": contado,
            "diferenca": diferenca, "status": status}


def conferir_visita(itens):
    """Confere uma visita: lista de dicts com sku, esperado e contado."""
    if not itens:
        raise ValueError("a visita precisa de pelo menos um item")
    vistos = set()
    resultado = []
    for item in itens:
        sku = str(item.get("sku", "")).strip()
        if not sku:
            raise ValueError("todo item precisa de um SKU")
        if sku in vistos:
            raise ValueError(f"SKU duplicado na visita: {sku}")
        vistos.add(sku)
        resultado.append({"sku": sku, **conferir_sku(item["esperado"], item["contado"])})
    return {
        "itens": resultado,
        "total_skus": len(resultado),
        "skus_com_divergencia": sum(1 for i in resultado if i["status"] != "ok"),
        "visita_ok": all(i["status"] == "ok" for i in resultado),
    }


def responder_api(metodo, caminho, corpo=None):
    """Simula uma API REST pequena, para testar status e corpo sem servidor.

    Retorna (status_http, corpo_da_resposta).
    """
    if caminho == "/saude":
        if metodo != "GET":
            return 405, {"erro": "método não permitido"}
        return 200, {"status": "ok"}
    if caminho == "/conferencias":
        if metodo != "POST":
            return 405, {"erro": "método não permitido"}
        try:
            return 201, conferir_visita((corpo or {}).get("itens", []))
        except (TypeError, ValueError, KeyError) as exc:
            return 400, {"erro": str(exc)}
    return 404, {"erro": "rota não encontrada"}
