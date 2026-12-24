"""Arte do MB-EP49: mesa da ceia, mão do tio, mãos da família e telefone com a gravação real do scanner.
Corre na pasta do kit, com os quadros de comum/outro/scan copiados para scan/."""
import random, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
random.seed(7)
O = pathlib.Path('cards/ceia'); O.mkdir(exist_ok=True)
K = '#24140D'; PELE = '#D9976E'; SOMB = '#B9744E'; UNHA = '#F3C7AC'
def farofa(cx, cy, rx, ry, n, r=(4, 10)):
    s = ''
    for _ in range(n):
        x, y = random.gauss(cx, rx / 2), random.gauss(cy, ry / 2); a = random.uniform(*r)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{a:.1f}" ry="{a*random.uniform(.6,1):.1f}" transform="rotate({random.randint(0,180)} {x:.0f} {y:.0f})" fill="{random.choice(["#E8B64C","#F3CE74","#C98A2B","#DDA43A"])}" stroke="{K}" stroke-width="1.5"/>'
    return s
def manga(x, w, h, cor, cor2):
    z = ''.join(f'<path d="M{x+70+k*95} {-h/2+4} l26 {h/6-1.3} l-26 {h/6-1.3} l26 {h/6-1.3} l-26 {h/6-1.3} l26 {h/6-1.3} l-26 {h/6-1.3}" fill="none" stroke="{cor2}" stroke-width="13"/>' for k in range(int(w / 95) - 1))
    return f'<rect x="{x}" y="{-h/2}" width="{w}" height="{h}" fill="{cor}" stroke="{K}" stroke-width="9"/>{z}<rect x="{x-34}" y="{-h/2-14}" width="66" height="{h+28}" rx="22" fill="{cor2}" stroke="{K}" stroke-width="9"/>'
S = f'stroke="{K}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
# referencial do braço: x cresce ao longo do braço, 0 = ponta do polegar
tras = manga(400, 900, 270, '#B3202B', '#F4EFE4') + f'<path d="M300 -120 L420 -98 L420 98 L300 120 Z" fill="{PELE}" {S}/>' + \
  ''.join(f'<rect x="{x}" y="{y}" width="290" height="70" rx="35" fill="{SOMB}" {S}/>' for x, y in ((-40, -196), (-66, -134), (-60, -72), (-30, -10))) + \
  f'<path d="M150 -198 Q300 -210 345 -118 L345 118 Q300 176 190 150 Q110 120 118 -10 Z" fill="{PELE}" {S}/>'
frente = f'<path d="M345 124 Q250 150 176 112 L60 72 Q-6 48 6 -4 Q20 -48 82 -34 L210 2 Q290 20 345 -40 Z" fill="{PELE}"/><path d="M300 132 Q240 142 176 112 L60 72 Q-6 48 6 -4 Q20 -48 82 -34 L210 2 Q250 12 280 0" fill="none" {S}/><path d="M20 -8 Q34 -34 74 -22 Q92 -8 82 12 Q70 34 38 26 Q12 16 20 -8 Z" fill="{UNHA}" stroke="{K}" stroke-width="5"/><path d="M150 -4 q12 22 2 46 M170 0 q12 22 2 46" fill="none" stroke="{SOMB}" stroke-width="6"/>' + farofa(150, 52, 150, 60, 34) + farofa(250, -60, 110, 120, 26)
familia = lambda c1, c2, pele, som: manga(330, 900, 170, c1, c2) + f'<path d="M190 -70 Q250 -92 340 -66 L340 66 Q240 96 170 60 Z" fill="{pele}" {S}/><rect x="0" y="-56" width="230" height="52" rx="26" fill="{pele}" {S}/>' + ''.join(f'<rect x="120" y="{y}" width="110" height="44" rx="22" fill="{som}" {S}/>' for y in (-6, 32)) + f'<path d="M8 -36 q4 -14 24 -14 v26 q-20 0 -24 -12Z" fill="#F6D3BC" stroke="{K}" stroke-width="3"/>'
# mesa da ceia vista de quem está sentado, 1080x1920, desenhada só na área da TV
luz = ''.join(f'<g transform="translate({x} {y})"><circle r="46" fill="{c}" opacity=".18"/><path d="M-11 -12 h22 v-14 h-22z" fill="#2C3A2C"/><ellipse rx="15" ry="22" cy="8" fill="{c}" stroke="{K}" stroke-width="4"/></g>' for x, y, c in ((90, 520, '#FF6A5C'), (230, 560, '#FFD35C'), (400, 578, '#62D08A'), (560, 582, '#6DB4FF'), (720, 574, '#FF6A5C'), (880, 554, '#FFD35C'), (1010, 516, '#62D08A')))
toalha = ''.join(f'<rect x="0" y="{y}" width="1080" height="34" fill="#7C1720" opacity=".55"/>' for y in range(870, 1500, 110)) + ''.join(f'<path d="M{540+(x-540)*.55:.0f} 800 L{x} 1500 L{x+44} 1500 L{540+(x+44-540)*.55:.0f} 800Z" fill="#7C1720" opacity=".55"/>' for x in range(-300, 1400, 130))
prato = f'<g transform="translate(120 1255)"><ellipse rx="190" ry="96" fill="#EDE7DA" stroke="{K}" stroke-width="8"/><ellipse rx="140" ry="64" fill="#D8D0BE"/><ellipse cy="-14" rx="116" ry="52" fill="#DDA43A" stroke="{K}" stroke-width="7"/>{farofa(0,-26,150,46,90)}</g>'
peru = f'<g transform="translate(940 960)"><ellipse cy="66" rx="190" ry="62" fill="#EDE7DA" stroke="{K}" stroke-width="8"/><path d="M-140 40 Q-150 -80 0 -92 Q150 -80 140 40 Q0 96 -140 40Z" fill="#B5672B" {S}/><path d="M-120 20 Q-190 -20 -176 -76 q-22 -8 -14 -28 q22 -10 32 10 q26 -10 26 18 Q-104 -40 -60 -10" fill="#C97A38" {S}/><path d="M-60 -50 q50 -28 110 -8" fill="none" stroke="#E7A35E" stroke-width="12" stroke-linecap="round"/></g>'
copo = f'<g transform="translate(118 930)"><path d="M-62 -120 L-46 80 Q0 98 46 80 L62 -120Z" fill="#9FC6DD" fill-opacity=".35" {S}/><path d="M-55 -40 L-46 76 Q0 92 46 76 L55 -40 Q0 -20 -55 -40Z" fill="#7A3B1C" stroke="{K}" stroke-width="5"/><circle cx="-14" cy="6" r="9" fill="#fff" opacity=".35"/><circle cx="18" cy="34" r="6" fill="#fff" opacity=".35"/></g>'
ceia = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs><clipPath id="c"><rect x="17" y="293" width="1046" height="1132" rx="44"/></clipPath><radialGradient id="v" cx=".5" cy=".5" r=".72"><stop offset=".45" stop-color="#05070C" stop-opacity="0"/><stop offset="1" stop-color="#05070C" stop-opacity=".62"/></radialGradient><radialGradient id="b" cx=".5" cy=".5" r=".8"><stop offset="0" stop-color="#1C3550"/><stop offset=".6" stop-color="#0D1A2A"/><stop offset="1" stop-color="#05090F"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#b)"/><g clip-path="url(#c)"><rect y="290" width="1080" height="520" fill="#243B35"/>{"".join(f"<rect x={chr(34)}{x}{chr(34)} y={chr(34)}290{chr(34)} width={chr(34)}40{chr(34)} height={chr(34)}520{chr(34)} fill={chr(34)}#2B463F{chr(34)}/>" for x in range(20,1080,100))}<path d="M0 480 Q540 640 1080 476" fill="none" stroke="#1A2A1E" stroke-width="8"/>{luz}<rect y="800" width="1080" height="700" fill="#A9303A"/>{toalha}<rect y="792" width="1080" height="16" fill="{K}"/>{copo}{peru}{prato}<rect x="17" y="293" width="1046" height="1132" fill="url(#v)"/></g><rect x="17" y="293" width="1046" height="1132" rx="44" fill="none" stroke="#AACDF0" stroke-opacity=".25" stroke-width="5"/></svg>'
def svg(g, w, h, ox, oy): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><g transform="translate({ox} {oy})">{g}</g></svg>'
pecas = {'ceia': (ceia, 1080, 1920), 'mao_tras': (svg(tras, 1200, 460, 90, 230), 1200, 460), 'mao_frente': (svg(frente, 1200, 460, 90, 230), 1200, 460)}
for n, a in {'f1': ('#2E7D4F', '#F4EFE4', '#8A5638', '#6E4029'), 'f2': ('#2F5FA8', '#F2C14E', '#F0C3A0', '#D9A27C'), 'f3': ('#7B3FA0', '#F4EFE4', '#C68758', '#A66B41')}.items(): pecas[n] = (svg(familia(*a), 1200, 300, 20, 150), 1200, 300)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n, (s, w, h) in pecas.items():
        pg = b.new_page(viewport={'width': w, 'height': h}); pg.set_content(f'<style>body{{margin:0;background:transparent}}svg{{display:block}}</style>{s}'); pg.screenshot(path=str(O / f'{n}.png'), omit_background=True); pg.close()
    b.close()
# telefone: recorte da gravação real (comum/outro/scan), só os quadros com a carta já reconhecida
for j in range(9, 25):
    im = Image.open(f'scan/{j:03d}.jpg').convert('RGB').crop((178, 156, 902, 1580)); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((3, 3, im.width - 4, im.height - 4), 74, fill=255); im.putalpha(m); im.save(O / f'tel{j:02d}.png')
