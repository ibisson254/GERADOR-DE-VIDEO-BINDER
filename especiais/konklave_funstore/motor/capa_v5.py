import sys, pathlib
sys.argv = ['render.py', 'none']
import importlib.util
D = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location('r', D / 'render.py'); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
from PIL import Image, ImageDraw
T = 30.0
# ecrã: logo da Konklave por cima da chuva do fundador; dupla: Burn a apontar para o fliper
R._ecra = lambda t, w, h: R.imagem_tela(R.LOGO(int(110 * w / R.REF)), w, h)
R.estado_dupla = lambda t: ('quer', None)
R.nivel = lambda t: (None, 0.0)
im = R.compor(T, 1.0, None, dupla=True).convert('RGBA')
ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
for y in range(0, 640):  # escurece o topo para o título, em degradê
    do.line((0, y, 1080, y), fill=(0, 0, 0, int(190 * (1 - y / 640) + 40)))
im.alpha_composite(ov); d = ImageDraw.Draw(im)
def txt(s, y, tam, cor):
    f = R.F(tam, 'ExtraBold'); d.text((544, y + 5), s, font=f, fill=(0, 0, 0, 220), anchor='mm'); d.text((540, y), s, font=f, fill=cor, anchor='mm')
txt('A BAIXADA TAMBÉM', 294, 82, R.BRANCO)
txt('TEM SUA MESA', 382, 102, R.AMARELO)
d.rounded_rectangle((140, 430, 940, 482), 18, fill=(28, 30, 36, 235))
d.text((540, 456), 'MANA & BURN × TUBO · KONKLAVE', font=R.F(32, 'ExtraBold'), fill=R.BRANCO, anchor='mm')
out = im.convert('RGB'); out.save(D / 'MB_ESP07_CAPA_v5.jpg', quality=92)
# conferências: grelha 3:4 (y 240–1680) e miniatura
g = out.crop((0, 240, 1080, 1680)).resize((270, 360)); g.save(D / 'out/capa_grelha.jpg')
out.resize((108, 192)).resize((216, 384)).save(D / 'out/capa_mini.jpg')
print('ok')
