"""LL-COL01 · «Cola com a gente»: chamada aberta a artistas de lambe-lambe. 6 slides 1080x1350.
Uso: python3 -I carrossel.py <pasta_cartas> <pasta_saida> [--prazo "20/12"]
Cartas (Scryfall, não versionadas): <set>_<n>_png.png e <set>_<n>_art_crop.jpg para who_219, drc_39, dft_317.
Sem foto nem obra de terceiros: só cartas reais, creditadas. Nenhuma parceria é afirmada (comum/parcerias.md, regra 2)."""
import sys, os, cv2
args = [a for a in sys.argv[1:] if not a.startswith('--')]
PRAZO = sys.argv[sys.argv.index('--prazo') + 1] if '--prazo' in sys.argv else '20/12'
args = [a for a in args if a != PRAZO]
G, OUT = os.path.abspath(args[0]), os.path.abspath(args[1])
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../kit_carrossel')))
from motor_padrao import *
os.makedirs(OUT, exist_ok=True)

# Dados conferidos no Scryfall a 04/12/2026 (fontes.md)
N = {'who_219': ('Propaganda', 'WHO 219', 'Erikas Perl'), 'drc_39': ('Reality Shift', 'DRC 39', 'Villarrte'),
     'dft_317': ('Thunderous Velocipede', 'DFT 317', 'Eduardo Francisco')}
png = lambda n: f'{G}/{n}_png.png'
art = lambda n: f'{G}/{n}_art_crop.jpg'
def cr(n):
    extra = ' · Doctor Who © BBC' if n == 'who_219' else ''
    return f'{N[n][0]} ({N[n][1]}) · {N[n][2]} · © Wizards of the Coast{extra}'
TOPO = ((-1.0, -1.04, -45), (1.0, -1.04, 45))

def etiqueta(txt='CHAMADA ABERTA', x=96, y=92, ang=-2.5, bg='#111', fg='#FFD84A', fs=30):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({ang}deg);transform-origin:left;background:{bg};color:{fg};'
            f'font-family:AB;font-size:{fs}px;padding:8px 20px;letter-spacing:2px;white-space:nowrap">{txt}</div>')
def titulo(txt, top=236, fs=70, w=620, left=96):
    return (f'<div class="e" data-w="{w}" style="left:{left}px;top:{top}px;font-family:AB;font-size:{fs}px;line-height:1;color:#111;'
            f'transform:rotate(-1.5deg);transform-origin:left;letter-spacing:-1px">{txt}</div>')
def bloco(x, y, w, html, fs=33, ang=2):
    return (f'<div class="e" style="left:{x}px;top:{y}px;width:{w}px;white-space:normal;transform:rotate({ang}deg);transform-origin:left;'
            f'font-family:RB;font-weight:800;font-size:{fs}px;line-height:1.16;color:#111">{html}</div>')
def num(x, y, n, ang=0):
    return (f'<div class="e" style="left:{x}px;top:{y}px;transform:rotate({ang}deg);font-family:AB;font-size:64px;line-height:1;color:#E61E6E">{n}</div>')

S = {}
# 01 · CAPA: a carta que já é um muro de cartazes
b = fundo(0)
b = papel(b, 64, 190, 950, 260, -1.5, 1)
b = carta(b, png('who_219'), 320, 800, 450, -2.5, fitas=TOPO, fl=78)
b = papel(b, 600, 520, 420, 300, 2, 0, 3)
b = papel(b, 596, 860, 430, 150, -2, 2, 4)
b = rodape(b, 1230)
t = (titulo('ARTISTA DE LAMBE-LAMBE?', 216, 74, 900)
     + '<div class="e" data-w="900" style="left:96px;top:306px;font-family:AB;font-size:66px;line-height:1;color:#111;transform:rotate(-1.5deg);transform-origin:left">COLA COM A <b>GENTE.</b></div>'
     + traco(100, 380, 820, -1.5, 10)
     + '<div class="e" style="left:810px;top:566px;transform:translateX(-50%) rotate(2deg);text-align:center;font-family:BC;font-size:34px;color:#111">FAÇA UM CARTAZ</div>'
     + '<div class="e" data-w="370" style="left:810px;top:612px;transform:translateX(-50%) rotate(2deg);text-align:center;font-family:AB;font-size:60px;line-height:.98;color:#111">SOBRE<br>MAGIC</div>'
     + traco(650, 752, 330, 2, 8)
     + '<div class="e" style="left:810px;top:890px;transform:translateX(-50%) rotate(-2deg);text-align:center;font-family:BC;font-size:30px;line-height:1.05;color:#111">NA CAPA<br><span style="font-family:AB;font-size:34px">PROPAGANDA</span><br><b>DOCTOR WHO · Nº 219</b></div>')
c = (etiqueta() + rodape_txt(1230, 'Arraste para ver <y>como participar</y>', cr('who_219'), 44))
S['01_capa'] = (b, t, c)

# 02 · O MURO JÁ ESTÁ NAS CARTAS
b = fundo(5)
b = papel(b, 64, 190, 950, 200, -1.5, 1, 30)
b = carta(b, png('drc_39'), 300, 770, 440, -2.5, fitas=TOPO, fl=78)
b = papel(b, 570, 470, 450, 600, 2, 0, 32)
b = rodape(b, 1235)
t = (titulo('O MURO JÁ ESTÁ NAS CARTAS', 236, 62, 900) + traco(104, 306, 800, -1.5, 9)
     + bloco(606, 520, 390, 'Tem carta de Magic com <b>cartaz colado</b> na parede e com <b>mural pintado</b> no muro.<br><br>'
             'Agora a gente quer o caminho contrário:', 31)
     + '<div class="e" data-w="400" style="left:796px;top:900px;transform:translateX(-50%) rotate(2deg);text-align:center;font-family:AB;font-size:54px;line-height:.98;color:#111">MAGIC<br>NO MURO</div>')
S['02_o_muro'] = (b, t + etiqueta(), rodape_txt(1235, 'Do muro da carta para o <y>muro de verdade</y>.', cr('drc_39'), 44))

# 03 · O DESAFIO
b = fundo(2)
b = papel(b, 64, 190, 820, 150, -1.5, 1, 50)
b = carta(b, png('dft_317'), 790, 760, 400, 2.5, fitas=TOPO, fl=72)
b = papel(b, 70, 400, 530, 640, -1.5, 0, 51)
b = rodape(b, 1235)
t = (titulo('O DESAFIO', 230, 76, 700) + traco(104, 310, 480, -1.5, 9)
     + bloco(106, 440, 480, 'Crie um <b>cartaz</b> de lambe-lambe sobre a cultura de Magic.', 35, -1.5)
     + bloco(110, 620, 460, '· a mesa de sexta na loja<br>· o fichário de cartas<br>· a carta que você nunca esquece<br>· quem joga com você', 29, -1.5)
     + '<div class="e" data-w="460" style="left:112px;top:900px;transform:rotate(-1.5deg);transform-origin:left;font-family:PF;font-style:italic;font-weight:700;font-size:28px;line-height:1.2;color:#2b2b2b">Arte sua, do seu jeito.<br>Não copie ilustração oficial.</div>')
c = ('<div style="position:absolute;left:690px;top:408px;transform:rotate(4deg);background:#10893E;color:#fff;font-family:AB;font-size:22px;padding:6px 14px;letter-spacing:1px">ARTE DO BRASIL</div>'
     + etiqueta() + rodape_txt(1235, 'O tema é Magic. <y>O estilo é seu.</y>', cr('dft_317'), 44))
S['03_desafio'] = (b, t, c)

# 04 · COMO PARTICIPAR
b = fundo(4)
b = papel(b, 64, 190, 860, 150, -1.5, 1, 60)
b = papel(b, 80, 380, 920, 680, -1, 0, 61)
b, _ = impressa(b, cv2.imread(art('who_219')), 870, 410, 210, 4, fitas=((0, -1, -8),), seed=62)
b = rodape(b, 1235)
t = (titulo('COMO PARTICIPAR', 230, 72, 860) + traco(104, 306, 640, -1.5, 9)
     + num(120, 430, '1') + bloco(200, 440, 520, 'Faça o cartaz: no papel, colado num muro, ou no digital.', 32, 0)
     + num(120, 610, '2') + bloco(200, 620, 700, 'Poste a foto no seu perfil com <b>#MuroBINDER</b> e marque <b>@binder_vision</b>. Perfil fechado? Mande por DM.', 32, 0)
     + num(120, 830, '3') + bloco(200, 840, 700, f'Prazo: <b>até {PRAZO}</b>.', 36, 0)
     + '<div class="e" data-w="760" style="left:200px;top:930px;font-family:PF;font-style:italic;font-weight:700;font-size:27px;line-height:1.2;color:#2b2b2b">Vai colar na rua? Só em muro liberado.</div>')
S['04_como_participar'] = (b, t + etiqueta(), rodape_txt(1235, 'Marque <y>@binder_vision</y> + <y>#MuroBINDER</y>', 'Arte: ' + cr('who_219'), 42))

# 05 · O QUE ACONTECE DEPOIS
b = fundo(1)
b = papel(b, 64, 190, 900, 150, -1.5, 1, 70)
b = papel(b, 80, 390, 600, 660, -1.5, 0, 71)
b, _ = impressa(b, cv2.imread(art('drc_39')), 830, 470, 300, 3, fitas=((0, -1, -8),), seed=72)
b, _ = impressa(b, cv2.imread(art('dft_317')), 830, 760, 300, -2.5, fitas=((0, -1, 7),), seed=73)
b = rodape(b, 1235)
t = (titulo('E DEPOIS?', 230, 76, 860) + traco(104, 306, 420, -1.5, 9)
     + bloco(112, 430, 540, 'Os cartazes escolhidos vão para um <b>carrossel</b> e um <b>Story</b> do @binder_vision.', 32, -1.5)
     + bloco(116, 640, 530, '· seu nome e seu @ em cada página<br>· convite de collab no Instagram<br>· a arte continua sua', 30, -1.5)
     + '<div class="e" data-w="540" style="left:118px;top:870px;transform:rotate(-1.5deg);transform-origin:left;font-family:PF;font-style:italic;font-weight:700;font-size:31px;line-height:1.2;color:#2b2b2b">Nada é publicado sem a sua autorização por escrito.</div>')
S['05_e_depois'] = (b, t + etiqueta(), rodape_txt(1235, 'Seu cartaz, <y>seu nome</y>, sua collab.', 'Artes: Reality Shift (DRC 39) · Villarrte · Thunderous Velocipede (DFT 317) · Eduardo Francisco · © WotC', 42))

# 06 · PARTICIPAÇÃO
b = fundo(6)
b, _ = impressa(b, cv2.imread(art('who_219')), 230, 300, 300, -3, fitas=((0, -1, -8),), seed=81)
b, _ = impressa(b, cv2.imread(art('drc_39')), 540, 340, 300, 2, fitas=((0, -1, 6),), seed=82)
b, _ = impressa(b, cv2.imread(art('dft_317')), 850, 300, 300, -2, fitas=((0, -1, -7),), seed=83)
b = papel(b, 70, 700, 940, 330, -1, 0, 84)
b = rodape(b, 1235)
t = ('<div class="e" data-w="860" style="left:106px;top:742px;transform:rotate(-1deg);transform-origin:left;font-family:AB;font-size:58px;line-height:1.04;color:#111">CONHECE ALGUÉM<br>QUE FAZ <b>LAMBE-LAMBE?</b></div>'
     '<div class="e" data-w="860" style="left:110px;top:900px;transform:rotate(-1deg);transform-origin:left;font-family:PF;font-style:italic;font-weight:700;font-size:32px;color:#2b2b2b">Marque essa pessoa nos comentários.</div>')
S['06_participacao'] = (b, t + etiqueta(y=1010, x=640, ang=-3), rodape_txt(1235, 'Chamada aberta · <y>BINDER</y>', 'Artes acima: Erikas Perl · Villarrte · Eduardo Francisco · © Wizards of the Coast · Doctor Who © BBC', 44))

for nome, (b, t, c) in S.items():
    render(b, t, c, os.path.join(OUT, f'{nome}.png')); print(nome)
