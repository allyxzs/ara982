import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from geoeng.core import (avaliar, cenario, grafico_svg, por_id,
                         resultado_demo, texto_demo)
from geoeng.server import criar_servidor


class TestNucleo(unittest.TestCase):
    def test_aerossol_exige_cautela_maxima(self):
        a = avaliar(por_id("aerossol"))
        self.assertGreaterEqual(a["indice_cautela"], 7.5)
        self.assertIn("NÃO AVANÇAR", a["faixa"])
        self.assertTrue(a["simulacao"])

    def test_nenhuma_recomendacao_de_implantacao(self):
        for a in cenario():
            self.assertIn("não recomenda implantar", a["recomendacao_implantacao"])
            self.assertNotIn("RECOMENDADO IMPLANTAR", a["faixa"])

    def test_ranking_menor_cautela_primeiro(self):
        ranking = cenario()
        cautelas = [a["indice_cautela"] for a in ranking]
        self.assertEqual(cautelas, sorted(cautelas))
        self.assertEqual(ranking[0]["id"], "florestas")

    def test_pesos_mudam_o_indice(self):
        so_governanca = avaliar(por_id("espelhos"), {"risco": 0, "etica": 0, "governanca": 3})
        so_risco = avaliar(por_id("espelhos"), {"risco": 3, "etica": 0, "governanca": 0})
        self.assertGreater(so_governanca["indice_cautela"], so_risco["indice_cautela"])

    def test_validacao(self):
        with self.assertRaises(ValueError):
            cenario({"risco": 0, "etica": 0, "governanca": 0})
        with self.assertRaises(ValueError):
            por_id("inexistente")

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(resultado_demo(), resultado_demo())
        self.assertIn("SIMULAÇÃO", texto_demo())
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("sem recomendação de implantação", grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.fio = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.fio.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, rota):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{rota}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health_demo_pagina(self):
        _, corpo = self._get("/api/health")
        self.assertEqual(json.loads(corpo),
                         {"ok": True, "agente": "ara982", "porta": 9820})
        _, corpo = self._get("/api/demo")
        self.assertEqual(len(json.loads(corpo)["ranking"]), 5)
        _, html = self._get("/")
        self.assertIn("guarda-sol", html)
        self.assertIn("SIMULAÇÃO", html)

    def test_post_cenario(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/cenario",
            data=json.dumps({"pesos": {"risco": 2, "etica": 1, "governanca": 1}}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            dados = json.loads(r.read())
        self.assertEqual(len(dados["ranking"]), 5)
        self.assertTrue(dados["simulacao"])


if __name__ == "__main__":
    unittest.main()
