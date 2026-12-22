"""Servidor HTTP de verdade para a conferência de recebimento (estudo de QA).

Usa só a biblioteca padrão do Python (`http.server`): nada para instalar.
As regras continuam em `recebimento.py`; aqui elas viram rotas HTTP reais,
com método, status e corpo JSON de verdade — sem simulação.

Rodar:
    python3 servidor.py            # http://localhost:8000
    python3 servidor.py 9000       # outra porta

Rotas:
    GET  /saude          -> 200 {"status": "ok"}
    POST /conferencias   -> 201 com a conferência, ou 400 com {"erro": ...}
    qualquer outra rota  -> 404; método errado numa rota conhecida -> 405
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from recebimento import conferir_visita


class Manipulador(BaseHTTPRequestHandler):
    """Traduz pedidos HTTP reais para as regras de `recebimento.py`."""

    def _responder(self, status, corpo):
        dados = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_GET(self):
        if self.path == "/saude":
            self._responder(200, {"status": "ok"})
        elif self.path == "/conferencias":
            self._responder(405, {"erro": "método não permitido"})
        else:
            self._responder(404, {"erro": "rota não encontrada"})

    def do_POST(self):
        if self.path == "/saude":
            self._responder(405, {"erro": "método não permitido"})
            return
        if self.path != "/conferencias":
            self._responder(404, {"erro": "rota não encontrada"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length") or 0)
            corpo = json.loads(self.rfile.read(tamanho) or b"{}")
        except (ValueError, json.JSONDecodeError):
            self._responder(400, {"erro": "corpo não é JSON válido"})
            return
        try:
            self._responder(201, conferir_visita(corpo.get("itens", [])))
        except (TypeError, ValueError, KeyError, AttributeError) as exc:
            self._responder(400, {"erro": str(exc)})

    def do_DELETE(self):
        if self.path in ("/saude", "/conferencias"):
            self._responder(405, {"erro": "método não permitido"})
        else:
            self._responder(404, {"erro": "rota não encontrada"})

    def log_message(self, formato, *args):
        pass  # silêncio no terminal; os testes mostram o que importa


def criar_servidor(porta=8000):
    """Cria o servidor sem começar a atender (os testes usam porta 0)."""
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    servidor = criar_servidor(porta)
    print(f"Servidor de estudo em http://localhost:{porta} (Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        servidor.shutdown()
