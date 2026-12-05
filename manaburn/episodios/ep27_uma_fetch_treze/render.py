"""Render do MB-EP27 (formato só narração). Lê out/plano.json e out/audio.wav."""
import json, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

W, H, FPS = 1080, 1920, 30
D = "/home/claude/ep27"
plano = json.load(open(f"{D}/out/plano.json"))
med = json.load(open(f"{D}/out/mix_medidas.json"))
FIM_VOZ = med["fim_voz_s"]; HOLD = 0.45
OUTRO = "/home/claude/repo/comum/outro/outro_binder_916.mp4"

F = lambda n, s: ImageFont.truetype(f"{D}/fonts/{n}", s)
BANG = F("Bangers.ttf", 84); GEB = F("Geist-Bold.ttf", 42); GEB_S = F("Geist-Bold.ttf", 30)
GEM_S = F("Geist-Medium.ttf", 24); BANG_TAG = F("Bangers.ttf", 40); BANG_BIG = F("Bangers.ttf", 64)
AMARELO = (255, 216, 74); VERDE = (16, 185, 129)
COR = {"B": (229, 72, 77), "M": (59, 130, 246)}
NOME = {"B": "BURN", "M": "MANA"}

CARDS = {k: Image.open(f"{D}/cards/{f}.png").convert("RGBA") for k, f in {
    "zozu": "zo_zu_the_punisher", "ankh": "ankh_of_mishra", "dingus": "dingus_egg", "manabarbs": "manabarbs",
    "burning": "burning_earth", "ignus": "tunnel_ignus", "delta": "polluted_delta"}.items()}
CW = 640
CARD = {k: im.resize((CW, round(im.height * CW / im.width)), Image.LANCZOS) for k, im in CARDS.items()}
CTOP = 500

def fundo(im):
    w, h = im.size
    art = im.crop((int(w * .08), int(h * .11), int(w * .92), int(h * .55))).convert("RGB")
    s = max(W / art.width, H / art.height)
    art = art.resize((int(art.width * s) + 2, int(art.height * s) + 2), Image.LANCZOS)
    x = (art.width - W) // 2; y = (art.height - H) // 2
    art = art.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(34))
    a = np.asarray(art).astype(np.float32) * 0.42
    yy, xx = np.mgrid[0:H, 0:W]
    vig = 1 - 0.55 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 1.6)) ** 2)
    a *= np.clip(vig, .35, 1)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
BG = {k: fundo(im) for k, im in CARDS.items()}

# ---------- linha do tempo visual (tempos da fonte → convertidos com o plano) ----------
VIS = {
 "B1": [(None, "zozu", "EXEMPLO: 1 fetch = 13 de dano")],
 "B2": [(None, "zozu", "Terreno entra → 2 de dano\nem quem controla o terreno")],
 "M1": [(None, "zozu", "«that land's controller»:\no seu terreno também conta")],
 "B3": [(None, "ankh", "Ankh of Mishra · artefato\nTerreno entra → 2 de dano"),
        (13.12, "dingus", "Dingus Egg · artefato\nTerreno vai pro cemitério → 2")],
 "B4": [(None, "manabarbs", "Virou terreno pra mana → 1"),
        (17.04, "burning", "Terreno NÃO básico virado\npra mana → 1")],
 "M2": [(None, "burning", "«taps a nonbasic land for mana»"),
        (7.44, "delta", "Fetch: vira, paga 1 de vida e\nse sacrifica. Não gera mana.")],
 "B5": [(None, "ignus", "Terreno do oponente entra e já entrou\noutro no turno dele → 3")],
 "M3": [(None, "ignus", "Ruling: conta o terreno que já entrou,\nmesmo que já tenha saído do campo")],
 "B6": [(None, "delta", "A conta · EXEMPLO com tudo na mesa"),
        (24.4, "delta", "1. A fetch entra\nZo-Zu 2 + Ankh 2 = 4"),
        (25.867, "dingus", "2. A fetch é sacrificada\nDingus Egg = 2"),
        (27.12, "ignus", "3. O terreno buscado entra\nZo-Zu 2 + Ankh 2 + Ignus 3 = 7"),
        (28.693, "zozu", "13 de dano\n+ 1 de vida que a fetch cobra")],
 "B7": [(None, "zozu", None)],
}
CONT = [(24.4 + 0.8, 36), (25.867 + .55, 34), (28.0, 27), (30.0, 26)]  # tempos de fonte do B6

def src2t(seg, s):
    return seg["t0"] + (s - seg["src_a"]) / seg["tempo"]

eventos = []  # (t, card, info)
for seg in plano:
    for s, c, info in VIS[seg["id"]]:
        t = seg["t0"] if s is None else src2t(seg, s)
        eventos.append((t, c, info, seg["who"]))
eventos.sort(key=lambda e: e[0])
b6 = next(p for p in plano if p["id"] == "B6")
cont_ev = [(src2t(b6, s), v) for s, v in CONT]
b7 = next(p for p in plano if p["id"] == "B7")
heart_t = b7["words"][0][1]; follow_t = b7["words"][2][1]

def estado(t):
    cur = eventos[0]; prev = None
    for e in eventos:
        if e[0] <= t: prev, cur = cur, e
    return cur, prev

FLIP = 0.32

def desenha_carta(fr, nome, t_since, prev_nome, t):
    card = CARD[nome]
    if t < 0.18:  # abertura: impacto
        s = 1.06 - 0.06 * (t / 0.18)
        cw, ch = int(card.width * s), int(card.height * s)
        c = card.resize((cw, ch), Image.LANCZOS)
        dx = int(6 * math.sin(t * 90));
        fr.alpha_composite(c, ((W - cw) // 2 + dx, CTOP - (ch - card.height) // 2))
        return
    if prev_nome and prev_nome != nome and t_since < FLIP:
        p = t_since / FLIP
        if p < .5: im, k = CARD[prev_nome], 1 - p * 2
        else: im, k = card, (p - .5) * 2
        cw = max(2, int(im.width * k))
        c = im.resize((cw, im.height), Image.LANCZOS)
        fr.alpha_composite(c, ((W - cw) // 2, CTOP))
        return
    fr.alpha_composite(card, ((W - card.width) // 2, CTOP))

def caixa_info(fr, texto):
    if not texto: return
    d = ImageDraw.Draw(fr)
    linhas = texto.split("\n")
    lh = 52; pad = 26
    larg = max(d.textlength(l, font=GEB) for l in linhas) + pad * 2
    larg = min(larg, W - 80)
    alt = lh * len(linhas) + pad * 2 - 8
    x0 = (W - larg) / 2; y1 = CTOP - 28; y0 = y1 - alt
    ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle((x0, y0, x0 + larg, y1), 22, fill=(40, 40, 44, 178))
    fr.alpha_composite(ov)
    d = ImageDraw.Draw(fr)
    for i, l in enumerate(linhas):
        d.text((W / 2, y0 + pad + i * lh + 20), l, font=GEB, fill="white", anchor="mm")

def contador(fr, t):
    if t < b6["t0"] or t > b6["t1"] + 0.6: return
    val = 40; tch = -9
    for tt, v in cont_ev:
        if t >= tt: val, tch = v, tt
    d = ImageDraw.Draw(fr)
    x0, y0, x1, y1 = W / 2 - 230, 150, W / 2 + 230, 262
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(15, 23, 42, 230), outline=(255, 255, 255, 60), width=2)
    d.text((W / 2, y0 + 26), "VIDA DELE · EXEMPLO", font=GEM_S, fill=(200, 205, 215), anchor="mm")
    pop = 1 + 0.25 * max(0, 1 - (t - tch) / 0.25)
    f = F("Bangers.ttf", int(64 * pop))
    cor = (255, 110, 110) if val < 40 and t - tch < 0.6 else "white"
    d.text((W / 2, y0 + 74), str(val), font=f, fill=cor, anchor="mm")

def legenda(fr, t):
    seg = None
    for p in plano:
        if p["t0"] - 0.05 <= t <= p["t1"] + 0.12: seg = p
    if not seg: return
    ws = seg["words"]
    # blocos de até 3 palavras, quebrando na pontuação
    blocos, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or w[0].rstrip("*").endswith((".", "!", "?", ":", "…", ",")):
            blocos.append(cur); cur = []
    if cur: blocos.append(cur)
    bloco = None
    for b in blocos:
        if t >= b[0][1] - 0.04: bloco = b
    if bloco is None: return
    d = ImageDraw.Draw(fr)
    # etiqueta de quem fala
    who = seg["who"]; tag = NOME[who]
    tw = d.textlength(tag, font=BANG_TAG) + 36
    ty = CTOP + CARD["zozu"].height + 30
    d.rounded_rectangle((W / 2 - tw / 2, ty, W / 2 + tw / 2, ty + 50), 14, fill=COR[who] + (235,))
    d.text((W / 2, ty + 27), tag, font=BANG_TAG, fill="white", anchor="mm")
    palavras = []
    bloco = [w for w in bloco if t >= w[1] - 0.04]
    for w, s, e in bloco:
        marc = w.startswith("*") or "*" in w
        txt = w.replace("*", "").upper()
        palavras.append((txt, marc, s, e))
    sp = 22
    larg = [d.textlength(p[0], font=BANG) for p in palavras]
    tot = sum(larg) + sp * (len(palavras) - 1)
    fonte = BANG
    if tot > W - 120:
        k = (W - 120) / tot; fonte = F("Bangers.ttf", int(84 * k))
        larg = [d.textlength(p[0], font=fonte) for p in palavras]; tot = sum(larg) + sp * (len(palavras) - 1)
    x = W / 2 - tot / 2; y = ty + 112
    for (txt, marc, s, e), lw in zip(palavras, larg):
        if t < s - 0.04: break
        ativo = s - 0.04 <= t <= e + 0.05
        cor = AMARELO if marc else "white"
        sz = fonte.size
        if ativo and t - s < 0.12: sz = int(sz * (1 + 0.15 * (1 - (t - s) / 0.12)))
        f = fonte if sz == fonte.size else F("Bangers.ttf", sz)
        d.text((x + lw / 2, y), txt, font=f, fill=cor, anchor="mm", stroke_width=7, stroke_fill="black")
        x += lw + sp

def coracao(fr, cx, cy, r, alpha):
    ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    pts = []
    for i in range(120):
        a = i / 120 * 2 * math.pi
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((cx + x * r / 16, cy - y * r / 16))
    od.polygon(pts, fill=(237, 73, 86, int(255 * alpha)), outline=(255, 255, 255, int(255 * alpha)))
    fr.alpha_composite(ov)

def cta(fr, t):
    if t < heart_t - 0.05: return
    p = min(1, (t - heart_t) / 0.22)
    s = 0.6 + 0.4 * p + 0.15 * math.sin(min(1, (t - heart_t) / 0.5) * math.pi)
    coracao(fr, W / 2, CTOP + 330, 120 * s, min(1, p * 1.5))
    if t >= follow_t - 0.05:
        q = min(1, (t - follow_t) / 0.2)
        bw, bh = 560 * (0.8 + 0.2 * q), 120 * (0.8 + 0.2 * q)
        x0, y0 = W / 2 - bw / 2, CTOP + 520
        ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rounded_rectangle((x0 + 6, y0 + 10, x0 + bw + 6, y0 + bh + 10), 30, fill=(0, 0, 0, int(140 * q)))
        od.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 30, fill=VERDE + (int(255 * q),), outline=(255, 255, 255, int(255 * q)), width=5)
        fr.alpha_composite(ov)
        d = ImageDraw.Draw(fr)
        d.text((W / 2 - 34, y0 + bh / 2 + 3), "SEGUINDO", font=BANG_BIG, fill=(255, 255, 255, int(255 * q)), anchor="mm")
        # visto desenhado (a Bangers não tem o glifo)
        cx = W / 2 + 170; cy = y0 + bh / 2
        d.line([(cx - 22, cy), (cx - 6, cy + 18), (cx + 26, cy - 20)], fill=(255, 255, 255), width=11, joint="curve")

def quadro(t):
    (te, nome, info, who), prev = estado(t)
    fr = BG[nome].copy()
    desenha_carta(fr, nome, t - te, prev[1] if prev else None, t)
    if t - te >= FLIP * .5 or t < 1: caixa_info(fr, info)
    contador(fr, t)
    cta(fr, t)
    legenda(fr, t)
    return fr.convert("RGB")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "prev":
        for s in map(float, sys.argv[2:]):
            quadro(s).save(f"{D}/out/prev_{s:05.2f}.png")
        raise SystemExit
    n = int(round((FIM_VOZ + HOLD) * FPS))
    p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - "
                         f"-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {D}/out/corpo.mp4", shell=True, stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(quadro(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(f"ffmpeg -v error -y -i {D}/out/corpo.mp4 -i {OUTRO} -i {D}/out/audio.wav "
                   f"-filter_complex \"[0:v][1:v]concat=n=2:v=1:a=0[v]\" -map \"[v]\" -map 2:a -c:v libx264 -preset veryfast -crf 18 "
                   f"-pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -shortest -movflags +faststart {D}/out/MB_EP27_UMA_FETCH_TREZE_916.mp4",
                   shell=True, check=True)
    print("ok")
