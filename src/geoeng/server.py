"""Servidor local (só 127.0.0.1:9820), biblioteca padrão."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import cenario, resultado_demo, ROTULO
from .web import PAGINA_HTML

PORTA_PADRAO = 9820


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):  # silêncio no terminal
        pass

    def _json(self, status, valor):
        corpo = json.dumps(valor, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        rota = self.path.split("?")[0]
        if rota == "/":
            corpo = PAGINA_HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif rota == "/api/health":
            self._json(200, {"ok": True, "agente": "ara982", "porta": PORTA_PADRAO})
        elif rota == "/api/demo":
            self._json(200, resultado_demo())
        elif rota == "/api/cenario":
            self._json(405, {"erro": "método não permitido"})
        else:
            self._json(404, {"erro": "rota desconhecida"})

    def do_POST(self):
        rota = self.path.split("?")[0]
        if rota != "/api/cenario":
            self._json(404, {"erro": "rota desconhecida"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length", "0"))
            if tamanho > 256 * 1024:
                raise ValueError("corpo grande demais (máx. 256 KB)")
            corpo = json.loads(self.rfile.read(tamanho) or b"{}")
            pesos = corpo.get("pesos") if isinstance(corpo, dict) else None
            self._json(200, {"simulacao": True, "rotulo": ROTULO,
                             "ranking": cenario(pesos)})
        except (ValueError, json.JSONDecodeError) as e:
            self._json(400, {"erro": str(e)})


def criar_servidor(porta=PORTA_PADRAO):
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta=PORTA_PADRAO):
    servidor = criar_servidor(porta)
    print(f"ARA 982 em http://127.0.0.1:{porta} (só local)")
    servidor.serve_forever()
