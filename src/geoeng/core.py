"""Núcleo do ARA 982: cenários SIMULADOS e rotulados de intervenções
climáticas, avaliados com riscos, ética e governança em primeiro plano.

Modelo de brinquedo educacional. Este agente NUNCA recomenda implantar
geoengenharia: a saída máxima é "estudar com cautela" — e, para cenários
de alto risco, "não avançar sem governança global". Só biblioteca padrão.
"""

ROTULO = ("SIMULAÇÃO educacional rotulada — números fictícios de brinquedo; "
          "não é previsão climática nem recomendação de implantação")

# Intervenções fictícias parametrizadas (escalas 0..10, resfriamento em °C
# simulado). Valores ilustrativos para discutir cautela, não literatura.
INTERVENCOES = [
    {"id": "aerossol", "nome": "Aerossóis estratosféricos",
     "resfriamento_c": 0.8, "risco": 8.5, "etica": 9.0, "governanca": 9.5,
     "reversibilidade": 4.0, "maturidade": 3.0,
     "nota": "efeitos em chuvas e ozônio incertos; quem decide a dose do planeta?"},
    {"id": "nuvens", "nome": "Clareamento de nuvens marinhas",
     "resfriamento_c": 0.4, "risco": 6.0, "etica": 6.5, "governanca": 7.0,
     "reversibilidade": 7.5, "maturidade": 2.5,
     "nota": "regional, mas oceanos e pesca entram na conta"},
    {"id": "espelhos", "nome": "Espelhos orbitais",
     "resfriamento_c": 0.6, "risco": 5.0, "etica": 7.5, "governanca": 9.0,
     "reversibilidade": 8.0, "maturidade": 1.0,
     "nota": "caríssimo e lento; governança espacial inexistente para isso"},
    {"id": "alcalinizacao", "nome": "Alcalinização do oceano",
     "resfriamento_c": 0.2, "risco": 5.5, "etica": 5.0, "governanca": 6.0,
     "reversibilidade": 5.0, "maturidade": 2.0,
     "nota": "remove CO2 em vez de mascarar o Sol, mas mexe na química marinha"},
    {"id": "florestas", "nome": "Reflorestamento em larga escala (referência)",
     "resfriamento_c": 0.15, "risco": 1.5, "etica": 2.0, "governanca": 3.0,
     "reversibilidade": 9.0, "maturidade": 8.5,
     "nota": "não é geoengenharia solar: é remoção lenta, com co-benefícios"},
]


def _validar_pesos(pesos):
    if not isinstance(pesos, dict):
        raise ValueError("pesos deve ser um objeto {risco, etica, governanca}")
    saida = {}
    for chave in ("risco", "etica", "governanca"):
        v = pesos.get(chave, 1.0)
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not (0 <= v <= 10):
            raise ValueError(f"peso '{chave}' fora do intervalo 0..10")
        saida[chave] = float(v)
    if sum(saida.values()) == 0:
        raise ValueError("ao menos um peso deve ser positivo")
    return saida


def avaliar(intervencao, pesos=None):
    """Índice de cautela 0..10 (maior = mais cautela exigida)."""
    pesos = _validar_pesos(pesos or {})
    total = sum(pesos.values())
    cautela = (intervencao["risco"] * pesos["risco"]
               + intervencao["etica"] * pesos["etica"]
               + intervencao["governanca"] * pesos["governanca"]) / total
    # Irreversibilidade e imaturidade puxam a cautela para cima.
    cautela += (10 - intervencao["reversibilidade"]) * 0.08
    cautela += (10 - intervencao["maturidade"]) * 0.05
    cautela = round(min(10.0, cautela), 2)
    if cautela >= 7.5:
        faixa = "NÃO AVANÇAR sem governança global e consenso científico"
    elif cautela >= 5.0:
        faixa = "ESTUDAR APENAS em modelo e laboratório, com ética no centro"
    elif cautela >= 3.0:
        faixa = "PESQUISAR com cautela e monitoramento independente"
    else:
        faixa = "CAMINHO DE BAIXA CAUTELA relativa (ainda assim, simulação)"
    return {
        "simulacao": True,
        "rotulo": ROTULO,
        "id": intervencao["id"],
        "nome": intervencao["nome"],
        "resfriamento_simulado_c": intervencao["resfriamento_c"],
        "risco": intervencao["risco"],
        "etica": intervencao["etica"],
        "governanca": intervencao["governanca"],
        "reversibilidade": intervencao["reversibilidade"],
        "maturidade": intervencao["maturidade"],
        "indice_cautela": cautela,
        "faixa": faixa,
        "nota": intervencao["nota"],
        "recomendacao_implantacao": "nenhuma — este agente não recomenda implantar geoengenharia",
    }


def cenario(pesos=None):
    """Ranking por cautela crescente (menor cautela primeiro)."""
    avaliadas = [avaliar(i, pesos) for i in INTERVENCOES]
    return sorted(avaliadas, key=lambda a: a["indice_cautela"])


def por_id(id_):
    for i in INTERVENCOES:
        if i["id"] == id_:
            return i
    raise ValueError(f"intervenção desconhecida: {id_!r} "
                     f"(opções: {', '.join(i['id'] for i in INTERVENCOES)})")


DATA_REFERENCIA = "2026-12-16"
PESOS_DEMO = {"risco": 1.0, "etica": 1.0, "governanca": 1.0}


def resultado_demo():
    return {"simulacao": True, "rotulo": ROTULO,
            "data_referencia": DATA_REFERENCIA, "pesos": PESOS_DEMO,
            "ranking": cenario(PESOS_DEMO)}


def texto_demo():
    d = resultado_demo()
    linhas = [
        "ARA 982 — Geoengenharia Responsável (SIMULAÇÃO rotulada)",
        f"Data de referência fixa: {d['data_referencia']} · pesos iguais para risco/ética/governança",
        "",
    ]
    for a in d["ranking"]:
        linhas += [
            f"{a['nome']}",
            f"  resfriamento simulado {a['resfriamento_simulado_c']} °C · risco {a['risco']}/10"
            f" · ética {a['etica']}/10 · governança {a['governanca']}/10",
            f"  ÍNDICE DE CAUTELA {a['indice_cautela']}/10 → {a['faixa']}",
            f"  {a['nota']}",
            "",
        ]
    linhas.append("Nenhuma recomendação de implantação: cautela, ética e governança primeiro.")
    return "\n".join(linhas) + "\n"


def grafico_svg():
    """SVG determinístico: resfriamento simulado × índice de cautela."""
    ranking = cenario(PESOS_DEMO)
    W, H, base = 880, 430, 350
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f'<rect width="{W}" height="{H}" fill="#fdf6e3"/>',
        '<text x="440" y="42" text-anchor="middle" font-family="Georgia,serif" '
        'font-size="24" fill="#4a3b12">Cautela × resfriamento simulado (cenários fictícios)</text>',
        '<text x="440" y="68" text-anchor="middle" font-size="13" fill="#7a6a3f">'
        'âmbar: índice de cautela · azul: resfriamento simulado (°C × 10)</text>',
        f'<line x1="60" y1="{base}" x2="840" y2="{base}" stroke="#4a3b12" stroke-width="2"/>',
    ]
    for i, a in enumerate(ranking):
        x = 80 + i * 158
        h_c = a["indice_cautela"] * 26
        h_r = a["resfriamento_simulado_c"] * 10 * 26
        partes.append(f'<rect x="{x}" y="{base - h_c:.1f}" width="46" height="{h_c:.1f}" fill="#d9a441"/>')
        partes.append(f'<rect x="{x + 52}" y="{base - h_r:.1f}" width="46" height="{h_r:.1f}" fill="#5b8db8"/>')
        nome = a["nome"].split(" (")[0]
        partes.append(f'<text x="{x + 49}" y="{base + 22}" text-anchor="middle" font-size="11.5" fill="#4a3b12">{nome}</text>')
        partes.append(f'<text x="{x + 23}" y="{base - h_c - 8:.1f}" text-anchor="middle" font-size="13" font-weight="bold" fill="#a97a1f">{a["indice_cautela"]}</text>')
    partes.append('<text x="440" y="412" text-anchor="middle" font-size="12" fill="#7a6a3f">'
                  'ARA 982 · simulação educacional rotulada — sem recomendação de implantação</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
