"""MB-EP23 · picture-in-picture da dupla a reagir durante o Reel original (29/11/2026, pedido do fundador).
Renderiza a sala com as poses de reação (episode.js desta pasta: só close-ups, sem TV nem prova, bocas fechadas)
e recorta as duas personagens. Saída: pip/<nome>_%04d.png (330x362, borda amarela)."""
import pathlib
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
root = pathlib.Path('.').resolve(); out = root / 'pip'; out.mkdir(exist_ok=True)
SEQ = {'hype': (0.45, 2.6), 'aponta': (8.0, 2.0), 'murcha': (18.2, 2.6)}   # (início no kit, duração) — poses das falas 1, 3 e 7
W, H = 330, 362
mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], 26, fill=255)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto((root / 'index.html').as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300); pg.wait_for_function('window.READY()')
    for nome, (t0, du) in SEQ.items():
        for k in range(int(du * 30)):
            pg.evaluate(f'render({t0 + k / 30})'); pg.screenshot(path=str(out / '_f.png'))
            im = Image.open(out / '_f.png').convert('RGB').crop((0, 330, 820, 1230)).resize((W, H), Image.LANCZOS)
            fr = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fr.paste(im, (0, 0), mask)
            ImageDraw.Draw(fr).rounded_rectangle([0, 0, W - 1, H - 1], 26, outline=(255, 216, 74, 255), width=6)
            fr.save(out / f'{nome}_{k:04d}.png')
        print('ok', nome, int(du * 30))
    b.close()
