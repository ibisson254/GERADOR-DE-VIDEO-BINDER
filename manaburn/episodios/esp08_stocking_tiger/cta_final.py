"""MB-ESP08: chamada final pedida pelo fundador (24/12/2026, 09:23): seguir, compartilhar e baixar o BINDER.
Usa o fecho oficial do scanner sem o alterar até aos 3,5 s (antes do escurecer), sobe a logo e acrescenta três botões. Só texto no ecrã, sem voz.
Uso, na pasta do kit:  python3 cta_final.py outro_binder_916.mp4 fecho_cta.mp4   e depois juntar_fecho.py com o fecho_cta.mp4"""
import io, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
CORTE, DUR, ENTRA, FPS, W, H = 3.5, 2.9, (.3, .65, 1.0), 30, 1080, 1920       # sons_tigre.py usa CORTE e ENTRA
BOTOES = (('mais', 'Siga @binder_vision'), ('seta', 'Compartilhe com um amigo'), ('baixa', 'Baixe o BINDER Vision'))
VERDE, ESC, S = (33, 208, 122), (22, 34, 46), 2
def botao(icone, txt, forte):
    f = TTFont('node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor = None; b = io.BytesIO(); f.save(b); b.seek(0); F = ImageFont.truetype(b, 50 * S)
    im = Image.new('RGBA', (860 * S, 112 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cor = (4, 16, 12) if forte else (255, 255, 255)
    d.rounded_rectangle((3 * S, 3 * S, 857 * S, 109 * S), 34 * S, fill=VERDE if forte else ESC, outline=VERDE, width=4 * S)
    x, y, e = 70 * S, 56 * S, 7 * S; L = lambda *p: d.line([(x + a * S, y + b * S) for a, b in p], fill=cor, width=e, joint='curve')
    if icone == 'mais': L((-20, 0), (20, 0)); L((0, -20), (0, 20))
    if icone == 'seta': L((-22, 16), (-14, -4), (20, -4)); L((6, -18), (21, -4), (6, 10))
    if icone == 'baixa': L((0, -24), (0, 10)); L((-14, -3), (0, 11), (14, -3)); L((-20, 24), (20, 24))
    d.text((122 * S, 56 * S), txt, font=F, fill=cor, anchor='lm'); return im.resize((860, 112), Image.LANCZOS)
if __name__ == '__main__':
    src, out = sys.argv[1:3]; n0 = int(CORTE * FPS)
    raw = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-i', src, *a, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    ult = Image.frombytes('RGB', (W, H), raw('-vf', f"select='eq(n,{n0 - 1})'", '-frames:v', '1')); fundo = ult.getpixel((20, H - 20))
    B = [botao(i, t, k == 2) for k, (i, t) in enumerate(BOTOES)]; ease = lambda q: 1 - (1 - min(1, max(0, q))) ** 3
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-filter_complex',
        f'[0:v]trim=end_frame={n0},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[a];[1:v]format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        t = i / FPS; im = Image.new('RGB', (W, H), fundo); im.paste(ult, (0, -int(230 * ease(t / .3))))
        for k, b in enumerate(B):
            q = ease((t - ENTRA[k]) / .2)
            if q > 0:
                z = 1 + .06 * max(0, 1 - abs(t - ENTRA[k] - 1.1) / .15) if k == 2 else 1                 # o botão de baixar dá um pulso
                c = b.resize((int(860 * z), int(112 * z)), Image.LANCZOS) if z > 1 else b
                a = c.getchannel('A').point(lambda v: int(v * q)); im.paste(c.convert('RGB'), ((W - c.width) // 2, 1120 + 136 * k + (112 - c.height) // 2 + int(50 * (1 - q))), a)
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0; print(f'{out}: fecho até {CORTE}s + chamada de {DUR}s')
