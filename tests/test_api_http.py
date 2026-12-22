"""Testes da API HTTP de verdade (sem simulação).

Sobe o `servidor.py` numa porta livre, faz pedidos HTTP reais com `urllib`
(biblioteca padrão) e confere status e corpo JSON que voltam pela rede local.

Rodar a partir da raiz do projeto:
    python3 -m unittest discover -s tests -v
"""
import json
import sys
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from servidor import criar_servidor


class TestApiHttpReal(unittest.TestCase):
    """Pedidos reais contra o servidor local, um por cenário."""

    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)  # porta 0 = sistema escolhe uma livre
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def pedir(self, metodo, caminho, corpo=None):
        dados = None
        cabecalhos = {}
        if corpo is not None:
            dados = json.dumps(corpo).encode("utf-8")
            cabecalhos["Content-Type"] = "application/json"
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}{caminho}",
            data=dados, headers=cabecalhos, method=metodo)
        try:
            with urllib.request.urlopen(pedido) as resposta:
                return resposta.status, json.loads(resposta.read())
        except urllib.error.HTTPError as erro:
            return erro.code, json.loads(erro.read())

    def test_saude_retorna_200(self):
        status, corpo = self.pedir("GET", "/saude")
        self.assertEqual(status, 200)
        self.assertEqual(corpo["status"], "ok")

    def test_conferencia_valida_retorna_201(self):
        status, corpo = self.pedir("POST", "/conferencias", {"itens": [
            {"sku": "A", "esperado": 4, "contado": 4},
            {"sku": "B", "esperado": 5, "contado": 3},
        ]})
        self.assertEqual(status, 201)
        self.assertEqual(corpo["skus_com_divergencia"], 1)
        self.assertFalse(corpo["visita_ok"])

    def test_sku_duplicado_retorna_400(self):
        status, corpo = self.pedir("POST", "/conferencias", {"itens": [
            {"sku": "A", "esperado": 1, "contado": 1},
            {"sku": "A", "esperado": 2, "contado": 2},
        ]})
        self.assertEqual(status, 400)
        self.assertIn("duplicado", corpo["erro"])

    def test_contagem_negativa_retorna_400(self):
        status, corpo = self.pedir("POST", "/conferencias", {"itens": [
            {"sku": "A", "esperado": 4, "contado": -1}]})
        self.assertEqual(status, 400)
        self.assertIn("erro", corpo)

    def test_rota_desconhecida_retorna_404(self):
        status, _ = self.pedir("GET", "/nada")
        self.assertEqual(status, 404)

    def test_metodo_errado_retorna_405(self):
        status, _ = self.pedir("DELETE", "/saude")
        self.assertEqual(status, 405)


if __name__ == "__main__":
    unittest.main()
