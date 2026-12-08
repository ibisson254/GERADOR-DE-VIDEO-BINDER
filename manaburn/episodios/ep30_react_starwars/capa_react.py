"""MB-EP30 v2 · capa do React Magic × Star Wars: tela cheia com a pausa nos dois sóis, pergunta, foco «2027», Mana & Burn a reagir,
faixa «MANA & BURN · EP. 30» + «REACT». Tudo dentro do recorte 3:4 da grelha (y 240–1680). Uso: python3 capa_react.py saida.png"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import render_v2 as R
from PIL import Image, ImageDraw, ImageFilter
cw = 680; s = R.recorte(R.STILL["19.5"], *R.ancora(330, 420, 540, 640, cw), cw).convert("RGBA"); s.alpha_composite(R.VIG)
fr = s
sp = R.sprite("choque", "open", "closed"); fr.alpha_composite(sp, (int(R.W / 2 - sp.width / 2 + 10), 1040))
R.titulo_grande(fr, "MAGIC × STAR WARS?", 318, 100)
# foco «2027» sobre o ecrã, com brilho
g = Image.new("RGBA", fr.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
dg.text((540, 905), "2027", font=R.GB(230), fill=(255, 216, 74, 200), anchor="mm"); g = g.filter(ImageFilter.GaussianBlur(22)); fr.alpha_composite(g)
d = ImageDraw.Draw(fr); d.text((540, 905), "2027", font=R.GB(230), fill=R.AMARELO, anchor="mm", stroke_width=16, stroke_fill=(5, 10, 16))
d.rectangle((0, 1560, R.W, 1660), fill=(5, 10, 16))
d.text((60, 1610), "MANA & BURN · EP. 30", font=R.BF(66), fill=R.AMARELO, anchor="lm")
d.text((R.W - 60, 1610), "REACT", font=R.BF(66), fill=R.BRANCO, anchor="rm")
fr = fr.convert("RGB"); fr.save(sys.argv[1])
g = fr.crop((0, 240, 1080, 1680)).resize((270, 360)); g.save(sys.argv[1].replace(".png", "_grelha.png"))
print("ok")
