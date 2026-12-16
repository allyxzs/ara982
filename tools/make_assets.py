#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (PIL): guarda-sol planetário
sobre o globo, placas de cautela; no GIF o guarda-sol abre aos poucos."""
import math, os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W, H = 960, 600

def fonte(tam, negrito=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if negrito
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, tam) if os.path.exists(p) else ImageFont.load_default()

def quadro(abertura, texto):
    img = Image.new("RGB", (W, H), (191, 227, 242))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 452, W, H], fill=(242, 227, 179))
    d.ellipse([812, 96, 892, 176], fill=(244, 197, 66))  # sol
    cx, cy, r = 480, 452, 118  # globo
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(91, 141, 184))
    for dx, dy, rr in [(-52, -38, 44), (36, -58, 36), (6, 34, 40), (-70, 40, 28)]:
        d.ellipse([cx+dx-rr, cy+dy-rr//2, cx+dx+rr, cy+dy+rr//2], fill=(127, 176, 105))
    # copa do guarda-sol: leque que abre com `abertura` (0..1)
    meia = 300 * abertura
    topo = 128
    for k in range(8):
        a0 = math.pi + k * math.pi / 8
        a1 = math.pi + (k + 1) * math.pi / 8
        pts = [(480, 300),
               (480 + meia * math.cos(a0), 300 + (topo - 300) * abs(math.sin(a0)) * 1.6),
               (480 + meia * math.cos(a1), 300 + (topo - 300) * abs(math.sin(a1)) * 1.6)]
        d.polygon(pts, fill=(232, 177, 60) if k % 2 == 0 else (253, 246, 227),
                  outline=(169, 122, 31))
    d.line([480, 300, 480, 356], fill=(109, 83, 32), width=8)
    for x, y, rotulo in [(96, 392, "! RISCO"), (742, 356, "! ETICA"),
                         (150, 496, "! GOVERNANCA"), (700, 500, "! QUEM DECIDE?")]:
        d.rectangle([x, y, x + 168, y + 40], fill=(255, 248, 220), outline=(169, 122, 31), width=3)
        d.rectangle([x + 80, y + 40, x + 88, y + 72], fill=(109, 83, 32))
        d.text((x + 84, y + 8), rotulo, font=fonte(19, True), fill=(74, 59, 18), anchor="ma")
    d.rectangle([0, 0, W, 86], fill=(255, 253, 244))
    d.text((28, 14), "ARA 982 — Geoengenharia Responsável", font=fonte(33, True), fill=(74, 59, 18))
    d.text((28, 54), "SIMULAÇÃO rotulada · cautela, ética e governança primeiro · sem recomendação",
           font=fonte(19), fill=(122, 106, 63))
    d.rounded_rectangle([262, 540, 698, 588], 12, fill=(169, 122, 31))
    d.text((480, 551), texto, font=fonte(23, True), fill=(255, 255, 255), anchor="ma")
    return img

def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    quadro(1.0, "cautela máxima: aerossóis 9,83/10").save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [quadro(a / 10, f"abrindo o guarda-sol… {a * 10}%") for a in range(2, 11)]
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=160, loop=0)
    print("assets gerados: print.png, demo.gif")

if __name__ == "__main__":
    main()
