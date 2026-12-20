"""Testes automatizados (unittest, biblioteca padrão do Python).

Rodar a partir da raiz do projeto:
    python3 -m unittest discover -s tests -v
"""
import sqlite3
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from recebimento import conferir_sku, conferir_visita, responder_api


class TestConferirSku(unittest.TestCase):
    """Testes unitários da regra de um SKU."""

    def test_contagem_igual_fica_ok(self):
        self.assertEqual(conferir_sku(10, 10)["status"], "ok")

    def test_contagem_menor_fica_faltando(self):
        resultado = conferir_sku(10, 8)
        self.assertEqual(resultado["status"], "faltando")
        self.assertEqual(resultado["diferenca"], -2)

    def test_contagem_maior_fica_sobrando(self):
        self.assertEqual(conferir_sku(10, 12)["status"], "sobrando")

    def test_zero_e_valido(self):
        self.assertEqual(conferir_sku(0, 0)["status"], "ok")

    def test_negativo_e_rejeitado(self):
        with self.assertRaises(ValueError):
            conferir_sku(10, -1)

    def test_texto_e_rejeitado(self):
        with self.assertRaises(TypeError):
            conferir_sku("10", 10)

    def test_booleano_nao_conta_como_numero(self):
        with self.assertRaises(TypeError):
            conferir_sku(True, 1)


class TestConferirVisita(unittest.TestCase):
    """Testes de integração: vários SKUs na mesma visita, sem misturar."""

    def test_skus_contados_separados(self):
        visita = conferir_visita([
            {"sku": "A", "esperado": 5, "contado": 5},
            {"sku": "B", "esperado": 5, "contado": 3},
        ])
        self.assertFalse(visita["visita_ok"])
        self.assertEqual(visita["skus_com_divergencia"], 1)
        self.assertEqual(visita["itens"][0]["status"], "ok")

    def test_sku_duplicado_e_rejeitado(self):
        with self.assertRaises(ValueError):
            conferir_visita([
                {"sku": "A", "esperado": 1, "contado": 1},
                {"sku": "A", "esperado": 2, "contado": 2},
            ])

    def test_visita_vazia_e_rejeitada(self):
        with self.assertRaises(ValueError):
            conferir_visita([])


class TestApiSimulada(unittest.TestCase):
    """Testes de API: status HTTP e corpo, no espírito dos testes do Postman."""

    def test_saude_retorna_200(self):
        status, corpo = responder_api("GET", "/saude")
        self.assertEqual(status, 200)
        self.assertEqual(corpo["status"], "ok")

    def test_conferencia_valida_retorna_201(self):
        status, corpo = responder_api("POST", "/conferencias", {
            "itens": [{"sku": "A", "esperado": 4, "contado": 4}]})
        self.assertEqual(status, 201)
        self.assertTrue(corpo["visita_ok"])

    def test_conferencia_invalida_retorna_400(self):
        status, corpo = responder_api("POST", "/conferencias", {
            "itens": [{"sku": "A", "esperado": 4, "contado": -1}]})
        self.assertEqual(status, 400)
        self.assertIn("erro", corpo)

    def test_rota_desconhecida_retorna_404(self):
        self.assertEqual(responder_api("GET", "/nada")[0], 404)

    def test_metodo_errado_retorna_405(self):
        self.assertEqual(responder_api("DELETE", "/saude")[0], 405)


class TestSqlBasico(unittest.TestCase):
    """SELECT, WHERE e JOIN básicos sobre uma base fictícia em memória."""

    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        self.con.executescript("""
            CREATE TABLE produtos (sku TEXT PRIMARY KEY, nome TEXT);
            CREATE TABLE conferencias (sku TEXT, esperado INT, contado INT);
            INSERT INTO produtos VALUES ('A', 'Arroz'), ('B', 'Feijão');
            INSERT INTO conferencias VALUES ('A', 10, 10), ('B', 10, 7);
        """)

    def test_join_com_where_acha_so_divergentes(self):
        linhas = self.con.execute("""
            SELECT p.nome, c.esperado - c.contado
            FROM conferencias c
            JOIN produtos p ON p.sku = c.sku
            WHERE c.contado <> c.esperado
        """).fetchall()
        self.assertEqual(linhas, [("Feijão", 3)])


if __name__ == "__main__":
    unittest.main()
