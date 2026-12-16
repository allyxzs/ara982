<p align="center">
  <img src="assets/demo.gif" width="820" alt="Guarda-sol planetário se abrindo sobre o globo, cercado de placas de cautela">
</p>

<p align="center">
  <img src="assets/logo.svg" width="96" alt="Guarda-sol sobre o globo terrestre">
</p>

<h1 align="center">ARA 982 — Geoengenharia Responsável</h1>

<p align="center"><em>Intervenções climáticas estudadas com cautela e ética — nunca com pressa.</em></p>

<p align="center">
  <img src="assets/print.png" width="820" alt="Guarda-sol planetário sobre o globo com placas de risco, ética, governança e quem decide">
</p>

A **Geoengenharia Responsável** avalia cenários de intervenções climáticas
(aerossóis estratosféricos, clareamento de nuvens, espelhos orbitais,
alcalinização do oceano — e reflorestamento como referência) por um
**índice de cautela** que combina **risco, ética e governança**, penalizado
por irreversibilidade e imaturidade. Você ajusta os pesos de cada cautela e
o ranking se reordena. Tudo **100% na sua máquina**, em Python só com a
biblioteca padrão.

> **Simulação rotulada e sem recomendação:** os números são **fictícios, de
> brinquedo educacional** — não são previsão climática nem literatura. E há
> uma regra dura no código: **este agente nunca recomenda implantar
> geoengenharia**. A saída máxima é "estudar apenas em modelo e
> laboratório"; para o cenário mais arriscado, "não avançar sem governança
> global e consenso científico". Quem decide a dose do planeta é uma
> pergunta ética e política, não um cálculo.

## Exemplo conferido (`./bin/ara982 demo`)

```
ARA 982 — Geoengenharia Responsável (SIMULAÇÃO rotulada)
Data de referência fixa: 2026-12-16 · pesos iguais para risco/ética/governança

Reflorestamento em larga escala (referência)
  ÍNDICE DE CAUTELA 2.32/10 → CAMINHO DE BAIXA CAUTELA relativa (ainda assim, simulação)

Alcalinização do oceano
  ÍNDICE DE CAUTELA 6.3/10 → ESTUDAR APENAS em modelo e laboratório, com ética no centro

Clareamento de nuvens marinhas
  ÍNDICE DE CAUTELA 7.08/10 → ESTUDAR APENAS em modelo e laboratório, com ética no centro

Espelhos orbitais
  ÍNDICE DE CAUTELA 7.78/10 → NÃO AVANÇAR sem governança global e consenso científico

Aerossóis estratosféricos
  ÍNDICE DE CAUTELA 9.83/10 → NÃO AVANÇAR sem governança global e consenso científico

Nenhuma recomendação de implantação: cautela, ética e governança primeiro.
```

<p align="center">
  <img src="assets/grafico.svg" width="820" alt="Gráfico de barras: índice de cautela e resfriamento simulado de cada cenário fictício">
</p>

## Como rodar

Requer Python 3.10+, zero dependências.

```sh
./bin/ara982 demo                          # cenários fictícios, pesos iguais
./bin/ara982 avaliar aerossol              # uma intervenção pelo id
./bin/ara982 cenario exemplo/cenario.json  # ranking com seus pesos
./bin/ara982 grafico assets/grafico.svg    # gráfico SVG determinístico
./bin/ara982 serve                         # http://127.0.0.1:9820
make check                                 # testes + diff do gráfico
```

Na página, um guarda-sol planetário se abre sobre o globo cercado de
placas de cautela; os controles deslizantes pesam risco, ética e
governança e a API local reavalia os cenários.

## API (só 127.0.0.1:9820)

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara982","porta":9820}` |
| `GET /api/demo` | ranking simulado com pesos iguais |
| `POST /api/cenario` | corpo `{"pesos":{...}}` → ranking por cautela |

## Testes

```sh
python3 -m unittest discover -s tests -v
```

## Privacidade

Local e privado: servidor só em `127.0.0.1`, sem rede externa, sem CDN,
sem telemetria.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
