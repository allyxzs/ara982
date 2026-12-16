"""CLI do ARA 982."""
import argparse
import json
import sys

from . import __version__
from .core import avaliar, cenario, grafico_svg, por_id, texto_demo, ROTULO
from .server import servir, PORTA_PADRAO


def main(argv=None):
    p = argparse.ArgumentParser(prog="ara982",
                                description="Geoengenharia Responsável — cenários simulados e rotulados")
    p.add_argument("--version", action="version", version=f"ara982 {__version__}")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("demo", help="cenários fictícios com pesos iguais")
    a = sub.add_parser("avaliar", help="avalia uma intervenção pelo id")
    a.add_argument("id")
    c = sub.add_parser("cenario", help="ranking a partir de JSON de pesos")
    c.add_argument("arquivo")
    g = sub.add_parser("grafico", help="gráfico SVG determinístico")
    g.add_argument("arquivo", nargs="?", default="assets/grafico.svg")
    s = sub.add_parser("serve", help="página + API local")
    s.add_argument("--porta", type=int, default=PORTA_PADRAO)
    args = p.parse_args(argv)

    try:
        if args.cmd == "demo":
            sys.stdout.write(texto_demo())
        elif args.cmd == "avaliar":
            print(json.dumps(avaliar(por_id(args.id)), ensure_ascii=False, indent=2))
        elif args.cmd == "cenario":
            with open(args.arquivo, encoding="utf-8") as fh:
                dados = json.load(fh)
            pesos = dados.get("pesos", dados) if isinstance(dados, dict) else None
            print(json.dumps({"simulacao": True, "rotulo": ROTULO,
                              "ranking": cenario(pesos)},
                             ensure_ascii=False, indent=2))
        elif args.cmd == "grafico":
            with open(args.arquivo, "w", encoding="utf-8") as fh:
                fh.write(grafico_svg())
            print(f"gráfico gravado em {args.arquivo}")
        elif args.cmd == "serve":
            servir(args.porta)
        else:
            p.print_help()
    except (ValueError, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    return 0
