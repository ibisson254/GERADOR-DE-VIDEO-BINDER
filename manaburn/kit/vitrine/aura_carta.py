"""Formato Vitrine (Mana & Burn) · aura na cor da carta, atrás da carta, nunca por cima da arte nem do texto.
Componente reutilizável: AuraCarta(png, tipo, largura) e .camada(t, intensidade) → RGBA do tamanho do canvas (carta + margem),
com a carta já composta. Tipos (tabela do formato, nucleo/DECISOES.md 14/12/2026):
  preto  → fumo escuro a subir das bordas, núcleo #1A1020, contorno violeta #6B3FA0 (denso=True: Decree, mais denso e a pulsar)
  branco → brilho branco-quente #FFF4D6, franja dourada #E8C36A, raios suaves a partir do topo
  vermelho, azul, verde → névoa da cor a subir devagar + contorno claro (MB-VIT02)
  incolor→ prata perolada #C9CED6 + sheen metálico (varrimento único, sheen(t0, dur))
Cálculo pesado a 1/4 da resolução; partículas leves; sem dependências além de numpy e Pillow."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

TIPOS = {
    "preto":   {"nucleo": (0x1A, 0x10, 0x20), "contorno": (0x6B, 0x3F, 0xA0), "part": (0x8E, 0x5C, 0xD0)},
    "branco":  {"nucleo": (0xFF, 0xF4, 0xD6), "contorno": (0xE8, 0xC3, 0x6A), "part": (0xFF, 0xF0, 0xC0)},
    "incolor": {"nucleo": (0xC9, 0xCE, 0xD6), "contorno": (0xE6, 0xEA, 0xF0), "part": (0xF2, 0xF4, 0xF8)},
    # MB-VIT02 (17/12/2026): cores do jogo em falta; mesmo desenho (névoa a subir + contorno), sem mexer nos três tipos de cima
    "vermelho": {"nucleo": (0xC8, 0x2A, 0x1C), "contorno": (0xFF, 0x6A, 0x3C), "part": (0xFF, 0xA0, 0x60)},
    "azul":     {"nucleo": (0x1E, 0x62, 0xC8), "contorno": (0x5C, 0xB4, 0xFF), "part": (0xA8, 0xD8, 0xFF)},
    "verde":    {"nucleo": (0x1E, 0x8A, 0x46), "contorno": (0x62, 0xD8, 0x7E), "part": (0xB0, 0xF0, 0xB8)},
}
Q = 4  # fator de redução do cálculo da aura


def _ruido(w, h, seed):
    r = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for cel in (64, 32, 16, 8):
        g = r.random((h // cel + 2, w // cel + 2)).astype(np.float32)
        im = Image.fromarray((g * 255).astype(np.uint8)).resize((w + 2 * cel, h + 2 * cel), Image.BICUBIC)
        acc += amp * (np.asarray(im, np.float32)[cel:cel + h, cel:cel + w] / 255); tot += amp; amp *= 0.55
    acc /= tot; return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)


class AuraCarta:
    def __init__(self, png, tipo, largura=920, margem=210, denso=False, seed=7):
        # MB-EP40 (22/12/2026): "azul+preto+branco" = carta multicolor; as cores repartem-se à volta da carta e rodam devagar
        self.cores = [TIPOS[c] for c in tipo.split("+")] if "+" in tipo else None
        self.tipo = "multi" if self.cores else tipo; self.cor = self.cores[0] if self.cores else TIPOS[tipo]; self.denso = denso
        c = Image.open(png).convert("RGBA")
        self.cw = largura; self.ch = round(largura * c.height / c.width)
        c = c.resize((self.cw, self.ch), Image.LANCZOS)
        raio = round(self.cw * 0.047)
        mask = Image.new("L", (self.cw, self.ch), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, self.cw - 1, self.ch - 1), raio, fill=255)
        a = np.minimum(np.asarray(c.split()[3]), np.asarray(mask)); c.putalpha(Image.fromarray(a))
        self.carta = c; self.M = margem
        self.W = self.cw + 2 * margem; self.H = self.ch + 2 * margem
        full = Image.new("L", (self.W, self.H), 0); full.paste(mask, (margem, margem))
        self.maskfull = full
        qw, qh = self.W // Q, self.H // Q; self.qw, self.qh = qw, qh
        mq = np.asarray(full.resize((qw, qh), Image.BILINEAR), np.float32) / 255
        self.mq = mq
        def blur(r): return np.asarray(Image.fromarray((mq * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
        self.g_perto = np.clip(blur(3) * 1.6 - mq, 0, 1)     # contorno (franja)
        self.g_longe = np.clip(blur(16) * 1.4 - mq * 0.6, 0, 1)  # brilho largo
        self.g_meio = np.clip(blur(7) * 1.5 - mq * 0.8, 0, 1)    # halo médio
        yy, xx = np.mgrid[0:qh, 0:qw].astype(np.float32)
        self.yy, self.xx = yy, xx
        self.noise = _ruido(qw, qh * 2, seed)
        self.noise2 = _ruido(qw, qh * 2, seed + 11)
        # sombra projetada suave
        sh = full.filter(ImageFilter.GaussianBlur(22)); self.sombra = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        sa = (np.asarray(sh, np.float32) * 0.65).astype(np.uint8)
        self.sombra.putalpha(Image.fromarray(np.roll(sa, 18, axis=0)))
        r = np.random.default_rng(seed + 3); n = 70
        ang = r.random(n) * 2 * np.pi
        self.part = {"u": r.random(n), "lado": r.integers(0, 4, n), "vel": 20 + r.random(n) * 40, "fase": r.random(n), "tam": 1.5 + r.random(n) * 2.5, "ang": ang}

    def _aura_q(self, t, k):
        """aura a 1/4: (rgb float, alpha float)"""
        c = self.cor; qh = self.qh
        if self.tipo == "multi":
            off = int((t * 20 / Q) % qh); n1 = self.noise[qh - off:2 * qh - off]
            nev = np.clip(n1 * 1.7 - 0.45, 0, 1)
            a_nev = np.clip((self.g_longe * 1.25 + self.g_meio * 0.6) * (0.55 + 0.75 * nev), 0, 1)
            a_fr = np.clip(self.g_perto * 1.25 + self.g_meio * 0.3, 0, 1)
            a = np.clip(a_nev * 0.95 + a_fr, 0, 1); w = np.clip(a_fr / (a + 1e-4), 0, 1)[..., None]
            m = len(self.cores); ang = np.arctan2((self.yy - qh / 2) * self.qw / qh, self.xx - self.qw / 2)
            pos = ((ang / (2 * np.pi) + 0.25 + t * 0.035) % 1.0) * m; i0 = pos.astype(int) % m
            f = np.clip((pos - np.floor(pos) - 0.5) / 0.36 + 0.5, 0, 1); f = (f * f * (3 - 2 * f))[..., None]   # cada cor com o seu trecho, passagem suave
            nuc = np.array([c_["contorno"] if c_ is TIPOS["preto"] else c_["nucleo"] for c_ in self.cores], np.float32)
            con = np.array([c_["part"] if c_ is TIPOS["preto"] else c_["contorno"] for c_ in self.cores], np.float32)
            mix = lambda v: v[i0] * (1 - f) + v[(i0 + 1) % m] * f
            return mix(nuc) * (1 - w) + mix(con) * w, a * k
        if self.tipo == "preto":
            off = int((t * 26 / Q) % qh)  # fumo a subir
            n1 = self.noise[qh - off:2 * qh - off] if off else self.noise[qh:2 * qh]
            n2 = self.noise2[(qh - int((t * 15 / Q) % qh)) % qh:][:qh]
            if n2.shape[0] < qh: n2 = np.vstack([n2, self.noise2[:qh - n2.shape[0]]])
            fumo = np.clip((n1 * 0.65 + n2 * 0.35) * 1.9 - 0.55, 0, 1)
            sobe = np.clip(1.25 - self.yy / qh * 0.7, 0.5, 1.25)
            dens = 1.35 if self.denso else 1.0
            pul = 1 + (0.18 * np.sin(2 * np.pi * t / 2.4) if self.denso else 0)
            a_fumo = np.clip((self.g_longe * 1.3 + self.g_meio * 0.6) * (0.35 + fumo) * sobe * dens * pul * 1.25, 0, 1)
            a_cont = np.clip((self.g_perto * 1.5 + self.g_meio * 0.55) * (0.8 + 0.3 * fumo) * pul, 0, 1)
            nuc = np.array(c["nucleo"], np.float32); vio = np.array(c["contorno"], np.float32)
            a = np.clip(a_fumo * 0.9 + a_cont, 0, 1)
            w = (a_cont / (a + 1e-4))[..., None]
            # fumo: violeta escuro (entre núcleo e contorno) para se ver contra o carvão
            fumo_cor = nuc * 0.35 + vio * 0.65
            rgb = fumo_cor * (1 - w) + vio * w
            return rgb, a * k
        if self.tipo == "branco":
            cx = self.qw / 2; cy = -self.qh * 0.08
            ang = np.arctan2(self.yy - cy, self.xx - cx); d = np.hypot(self.yy - cy, self.xx - cx)
            raios = (0.5 + 0.5 * np.sin(ang * 9 + t * 0.35)) ** 1.6 * np.clip(1 - d / (self.qh * 0.7), 0, 1) ** 1.5
            raios *= (1 - self.mq) * np.clip((self.qh * 0.62 - self.yy) / (self.qh * 0.3), 0, 1)
            a_glow = np.clip(self.g_longe * 1.05, 0, 1); a_fr = np.clip(self.g_perto * 1.1, 0, 1)
            a = np.clip(a_glow * 0.85 + a_fr + raios * 0.30, 0, 1)
            quente = np.array(c["nucleo"], np.float32); ouro = np.array(c["contorno"], np.float32)
            w = np.clip(a_fr / (a + 1e-4), 0, 1)[..., None]
            rgb = quente * (1 - w) + ouro * w
            return rgb, a * k
        if self.tipo in ("vermelho", "azul", "verde"):
            off = int((t * (30 if self.tipo == "vermelho" else 16) / Q) % qh)
            n1 = self.noise[qh - off:2 * qh - off]
            nev = np.clip(n1 * 1.7 - 0.45, 0, 1)
            a_nev = np.clip((self.g_longe * 1.1 + self.g_meio * 0.45) * (0.45 + 0.75 * nev), 0, 1)
            a_fr = np.clip(self.g_perto * 1.2 + self.g_meio * 0.25, 0, 1)
            a = np.clip(a_nev * 0.9 + a_fr, 0, 1); w = np.clip(a_fr / (a + 1e-4), 0, 1)[..., None]
            rgb = np.array(c["nucleo"], np.float32) * (1 - w) + np.array(c["contorno"], np.float32) * w
            return rgb, a * k
        # incolor
        n1 = self.noise[:qh]
        a_glow = np.clip(self.g_longe * (0.85 + 0.3 * n1), 0, 1); a_fr = np.clip(self.g_perto * 1.05, 0, 1)
        a = np.clip(a_glow * 0.8 + a_fr, 0, 1)
        perola = np.array(c["nucleo"], np.float32)
        tint = np.stack([np.full_like(n1, 0.96), 0.98 + 0.02 * n1, 1.0 + 0.03 * n1], -1)
        rgb = perola * tint
        return np.clip(rgb, 0, 255), a * k

    def camada(self, t, k=0.6, sheen=None):
        """RGBA (W×H) com sombra, aura e carta. k = intensidade (0,6 base; 1,0 nos momentos marcados).
        sheen = progresso 0..1 do varrimento metálico (só incolor) ou None."""
        rgb, a = self._aura_q(t, k)
        arr = np.dstack([np.clip(rgb, 0, 255), np.clip(a * 255, 0, 255)]).astype(np.uint8)
        aura = Image.fromarray(arr, "RGBA").resize((self.W, self.H), Image.BILINEAR)
        out = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        out.alpha_composite(aura)
        # partículas a subir junto às bordas
        d = ImageDraw.Draw(out); p = self.part; M = self.M
        for i in range(len(p["u"])):
            ph = (p["fase"][i] + t * p["vel"][i] / 400) % 1.0
            lado = p["lado"][i]; u = p["u"][i]
            if lado == 0:   x, y = M + u * self.cw, M - 8 - ph * 150
            elif lado == 1: x, y = M + self.cw + 10 + 30 * np.sin(6 * ph + i), M + self.ch * (1 - (u * 0.7 + ph * 0.3))
            elif lado == 2: x, y = M - 10 - 30 * np.sin(6 * ph + i), M + self.ch * (1 - (u * 0.7 + ph * 0.3))
            else:           x, y = M + u * self.cw, M + self.ch * (0.15 + 0.8 * (1 - ph)) if False else M - 8 - ph * 120
            al = int(255 * k * np.sin(np.pi * ph) * 0.6); r = p["tam"][i]
            col = (self.cores[i % len(self.cores)] if self.cores else self.cor)["part"] + (al,)
            d.ellipse((x - r, y - r, x + r, y + r), fill=col)
        out.alpha_composite(self.sombra)
        out.alpha_composite(self.carta, (self.M, self.M))
        if sheen is not None and 0 <= sheen <= 1:
            out.alpha_composite(self._sheen(sheen))
        return out

    def _sheen(self, s):
        W, H = self.cw, self.ch
        yy, xx = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32) * 2
        pos = (xx + yy * 0.55) / (W + H * 0.55)
        c = -0.25 + 1.5 * s
        band = np.exp(-((pos - c) / 0.055) ** 2) * 0.55 + np.exp(-((pos - c + 0.06) / 0.02) ** 2) * 0.35
        a = Image.fromarray((np.clip(band, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
        a = Image.fromarray(np.minimum(np.asarray(a), np.asarray(self.carta.split()[3])))
        lay = Image.new("RGBA", (W, H), (235, 240, 248, 0)); lay.putalpha(a)
        o = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0)); o.paste(lay, (self.M, self.M)); return o
