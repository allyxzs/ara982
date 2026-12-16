"""UI-objeto: guarda-sol planetário aberto sobre o globo, com placas de
cautela fincadas ao redor. Sem CDN, sem rede externa."""

PAGINA_HTML = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 982 — Geoengenharia Responsável</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Georgia,serif;color:#4a3b12;
background:linear-gradient(#bfe3f2 0 62%,#f2e3b3 62% 100%);min-height:100vh}
header{text-align:center;padding:20px 12px 2px}h1{margin:0;font-size:32px}
.sub{font-style:italic}.selo{display:inline-block;background:#fff3cd;border:2px dashed #b8860b;
border-radius:8px;padding:4px 12px;font-size:13px;margin-top:8px}
.cena{position:relative;height:330px;max-width:900px;margin:auto}
.sol{position:absolute;right:70px;top:8px;font-size:64px}
.guarda{position:absolute;left:50%;top:26px;transform:translateX(-50%);text-align:center}
.copa{width:440px;height:150px;background:repeating-conic-gradient(from -90deg at 50% 100%,#e8b13c 0 18deg,#fdf6e3 18deg 36deg);
border-radius:440px 440px 0 0;border:4px solid #a97a1f}
.cabo{width:8px;height:74px;background:#6d5320;margin:auto}
.globo{position:absolute;left:50%;bottom:8px;transform:translateX(-50%);font-size:150px;line-height:1}
.placa{position:absolute;background:#fff8dc;border:3px solid #a97a1f;border-radius:6px;
padding:6px 10px;font-size:13px;font-weight:bold;box-shadow:0 4px 8px rgba(0,0,0,.2)}
.placa::after{content:"";position:absolute;left:50%;top:100%;width:6px;height:34px;background:#6d5320}
.p1{left:36px;bottom:96px;transform:rotate(-4deg)}
.p2{right:30px;bottom:130px;transform:rotate(3deg)}
.p3{left:110px;bottom:18px;transform:rotate(2deg)}
.p4{right:120px;bottom:14px;transform:rotate(-3deg)}
.painel{max-width:900px;margin:8px auto 34px;background:#fffdf4;border:3px solid #a97a1f;
border-radius:14px;padding:18px 22px;box-shadow:0 8px 22px rgba(0,0,0,.18)}
label{display:block;font-size:14px;margin:10px 0 2px}input[type=range]{width:100%}
button{background:#a97a1f;color:#fff;border:0;border-radius:9px;padding:11px 22px;
font-size:16px;cursor:pointer;font-family:inherit}
#saida{white-space:pre-wrap;background:#fdf6e3;border-radius:9px;padding:12px;margin-top:14px;font-size:15px}
</style></head><body>
<header><h1>⛱ ARA 982 — Geoengenharia Responsável</h1>
<div class="sub">Um guarda-sol sobre o planeta inteiro pede, antes de tudo, cautela.</div>
<div class="selo">⚠ SIMULAÇÃO educacional rotulada — nenhuma recomendação de implantação</div></header>
<div class="cena">
<div class="sol">☀️</div>
<div class="guarda"><div class="copa"></div><div class="cabo"></div></div>
<div class="globo">🌍</div>
<div class="placa p1">⚠ RISCO</div>
<div class="placa p2">⚠ ÉTICA</div>
<div class="placa p3">⚠ GOVERNANÇA</div>
<div class="placa p4">⚠ QUEM DECIDE?</div>
</div>
<main class="painel">
<p>Quanto peso você dá a cada cautela? O ranking se reordena — mas nenhuma
intervenção vira "recomendada": a saída máxima é estudar com cautela.</p>
<label>Peso do risco: <b id="vr">1</b></label>
<input id="risco" type="range" min="0" max="3" step="0.5" value="1">
<label>Peso da ética: <b id="ve">1</b></label>
<input id="etica" type="range" min="0" max="3" step="0.5" value="1">
<label>Peso da governança: <b id="vg">1</b></label>
<input id="governanca" type="range" min="0" max="3" step="0.5" value="1">
<p><button id="rodar">Avaliar cenários simulados</button></p>
<div id="saida">Cinco cenários fictícios aguardando avaliação.</div>
</main>
<script>
const $=id=>document.getElementById(id);
for(const [r,v] of [["risco","vr"],["etica","ve"],["governanca","vg"]])
  $(r).addEventListener("input",()=>$(v).textContent=$(r).value);
$("rodar").onclick=async()=>{
  const pesos={risco:+$("risco").value,etica:+$("etica").value,governanca:+$("governanca").value};
  const r=await fetch("/api/cenario",{method:"POST",headers:{"Content-Type":"application/json"},
    body:JSON.stringify({pesos})});
  const d=await r.json();
  $("saida").textContent=r.ok?d.ranking.map(a=>
    a.nome+" — cautela "+a.indice_cautela+"/10 → "+a.faixa).join("\\n")
    +"\\n\\n("+d.rotulo+")":"Erro: "+d.erro;
};
</script></body></html>
"""
