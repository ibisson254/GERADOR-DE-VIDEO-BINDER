"""MB-EP23 · CORTE B (recompensa primeiro) · montagem do React com @magic_dequinta (28/11/2026), a partir do montar_react.py do MB-EP17.
Intercala os blocos do kit (Mana & Burn) com o Reel original de @magic_dequinta e as cartas em tela cheia.
Original: 720x954 (3:4) -> 1080 de largura sem corte lateral, centrado sobre o próprio vídeo desfocado (9:16).
O original passa a 1,08x (imagem e áudio, tom preservado) para a resposta do Mana cair antes dos 20 s.
29/11/2026 (pedido do fundador, pesquisa de reacts): dupla em picture-in-picture durante o Reel (pip_frames.py), cartas a 760 px
abaixo do PiP, e corte do trecho «duas aqui… quatro na pool».
uso (na pasta do kit, depois de render.py e de stems_kit.py burn.mp3 mana.mp3):  python3 montar_react.py original.mp4 kit.mp4 outro.mp4 saida.mp4
"""
import sys, json, subprocess, pathlib, shutil, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

ORIG_IN, KIT, OUTRO, OUT = sys.argv[1:5]
VEL = 1.08
TMP = pathlib.Path('react_tmp'); shutil.rmtree(TMP, ignore_errors=True); TMP.mkdir()
FPS = 30
FONT = '/mnt/skills/examples/canvas-design/canvas-fonts/GeistMono-Bold.ttf'
d = json.loads(open('data.js').read()[11:-1])
KIT_FIM = round(d['T_SLAM'] + 0.52, 3)

def run(*a):
    subprocess.run(a, check=True)

# áudio original normalizado (dois passos simplificados: loudnorm linear)
# original 3:4 -> 9:16 (fundo desfocado do próprio vídeo, sem corte lateral) e a 1,08x
ORIG = str(TMP / 'orig_916.mp4')
run('ffmpeg', '-y', '-loglevel', 'error', '-i', ORIG_IN, '-filter_complex',
    f'[0:v]setpts=PTS/{VEL},fps=30,split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.25:saturation=0.6[bg];'
    '[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1[v];'
    f'[0:a]atempo={VEL}[a2]', '-map', '[v]', '-map', '[a2]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-c:a', 'pcm_s16le', ORIG.replace('.mp4', '.mov'))
ORIG = ORIG.replace('.mp4', '.mov')
run('ffmpeg', '-y', '-loglevel', 'error', '-i', ORIG, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', str(TMP / 'orig.wav'))
V = lambda t: round(t / VEL, 3)   # tempo do Reel original -> tempo no ficheiro a 1,08x

CRED = ("drawtext=fontfile=%s:text='Partida\\: @magic_dequinta':x=40:y=150:fontsize=34:fontcolor=white:"
        "box=1:boxcolor=0x050A10@0.6:boxborderw=12" % FONT)
VF_ORIG = 'setsar=1,fps=30,' + CRED + ',format=yuv420p'
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30',
       '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']
segs = []
META = []

def kit(a, b):
    p = TMP / f's{len(segs):02d}_kit.mp4'
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a}', '-to', f'{b}', '-i', KIT,
        '-vf', 'fps=30,format=yuv420p,setsar=1', '-af', 'aresample=48000,afade=t=in:d=0.03', *ENC, str(p))
    segs.append(p); META.append(('kit', a, b))

def kit_abre(a, b, segura=0.6):
    """1.º plano do corte B: o kit abre num zapping (CH 06) no início da fala 3. Para o quadro 0 já mostrar a tela
    «6 MANAS» na TV, os primeiros `segura` s repetem o quadro de a+segura; o áudio segue o kit desde a."""
    fr = TMP / 'abre.png'
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a + segura}', '-i', KIT, '-frames:v', '1', str(fr))
    p = TMP / f's{len(segs):02d}_kit.mp4'
    run('ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-t', f'{segura}', '-i', str(fr), '-ss', f'{a + segura}', '-to', f'{b}', '-i', KIT,
        '-ss', f'{a}', '-to', f'{b}', '-i', KIT, '-filter_complex',
        '[0:v]fps=30,format=yuv420p,setsar=1[v0];[1:v]fps=30,format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v]',
        '-map', '[v]', '-map', '2:a', '-af', 'aresample=48000,afade=t=in:d=0.03', *ENC, str(p))
    segs.append(p); META.append(('kit', a, b))

def orig(a, b, pip=None):
    p = TMP / f's{len(segs):02d}_orig.mp4'
    if pip:
        run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a}', '-to', f'{b}', '-i', ORIG, '-ss', f'{a}', '-to', f'{b}', '-i', str(TMP / 'orig.wav'),
            '-stream_loop', '-1', '-framerate', '30', '-i', str(PIPDIR / f'{pip}_%04d.png'),
            '-filter_complex', f'[0:v]setsar=1,fps=30[o];[o][2:v]overlay={PIP_XY[0]}:{PIP_XY[1]}:shortest=1,{CRED},format=yuv420p[v]',
            '-map', '[v]', '-map', '1:a', '-af', 'afade=t=in:d=0.03', '-t', f'{b - a:.3f}', *ENC, str(p))
        segs.append(p); META.append(('orig', a, b)); return
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a}', '-to', f'{b}', '-i', ORIG, '-ss', f'{a}', '-to', f'{b}', '-i', str(TMP / 'orig.wav'),
        '-map', '0:v', '-map', '1:a', '-vf', VF_ORIG, '-af', 'afade=t=in:d=0.03', *ENC, str(p))
    segs.append(p); META.append(('orig', a, b))

def carta_png(nome, hl=None):
    im = Image.open(f'cards/{nome}.png').convert('RGBA')
    if hl:
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(ov); W, H = im.size
        for x, y, w, h in hl:
            dr.rectangle([x * W, y * H, (x + w) * W, (y + h) * H], fill=(255, 216, 74, 60), outline=(255, 216, 74, 255), width=4)
        im = Image.alpha_composite(im, ov)
    return im

PIPDIR = pathlib.Path('/home/user/kit_pip/pip') if not pathlib.Path('pip').exists() else pathlib.Path('pip')
PIP_XY = (1080 - 330 - 30, 120)   # canto superior direito, por baixo da tarja de crédito e acima da carta
def pip_frame(nome, i):
    fs = sorted(PIPDIR.glob(f'{nome}_*.png')); return Image.open(fs[i % len(fs)]).convert('RGBA')

def insercao(a, b, plano, flip_de=None, pip=None):
    """Carta em tela cheia sobre o original desfocado; áudio original contínuo.
    plano = [(t_rel, nome, hl)] trocas de destaque; flip_de = carta anterior (flip 0,32 s no início)."""
    fr = TMP / f'fr{len(segs):02d}'; fr.mkdir()
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a}', '-to', f'{b}', '-i', ORIG,
        '-vf', 'scale=1080:1920,fps=30,boxblur=24:2,eq=brightness=-0.22:saturation=0.7', str(fr / 'bg_%04d.png'))
    bgs = sorted(fr.glob('bg_*.png')); n = len(bgs)
    CW = 760
    cache = {}
    def carta(nome, hl):
        k = (nome, str(hl))
        if k not in cache:
            im = carta_png(nome, hl); cache[k] = im.resize((CW, round(im.height * CW / im.width)), Image.LANCZOS)
        return cache[k]
    for i, bgp in enumerate(bgs):
        t = i / FPS
        bg = Image.open(bgp).convert('RGBA')
        atual = [p for p in plano if p[0] <= t][-1]
        c = carta(atual[1], atual[2])
        esc = 1.0
        if flip_de and t < 0.32:            # flip no eixo Y: anterior encolhe, nova abre
            f = t / 0.32
            c = carta(flip_de, None) if f < 0.5 else c
            esc = abs(math.cos(math.pi * f))
        elif not flip_de and t < 0.18:       # entrada: pop 0,92 -> 1
            esc = 0.92 + 0.08 * (t / 0.18)
        w = max(2, round(c.width * esc)) if (flip_de and t < 0.32) else round(c.width * esc)
        h = c.height if (flip_de and t < 0.32) else round(c.height * esc)
        cc = c.resize((w, h), Image.BILINEAR) if (w, h) != c.size else c
        sh = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 20, w + 20, h + 20], 30, fill=(0, 0, 0, 150))
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        x = (1080 - w) // 2; y = 500 + (c.height - h) // 2
        bg.alpha_composite(sh, (x - 20, y - 4)); bg.alpha_composite(cc, (x, y))
        if pip: bg.alpha_composite(pip_frame(pip, i), PIP_XY)
        bg.convert('RGB').save(fr / f'v_{i:04d}.png')
    p = TMP / f's{len(segs):02d}_ins.mp4'
    run('ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', str(fr / 'v_%04d.png'), '-ss', f'{a}', '-to', f'{b}', '-i', str(TMP / 'orig.wav'),
        '-map', '0:v', '-map', '1:a', '-vf', CRED + ',format=yuv420p', '-shortest', *ENC, str(p))
    segs.append(p); META.append(('orig', a, b))

def congela(t, dur):
    """Pausa visual discreta na garrafa: quadro parado com aproximação lenta, pop curto."""
    fr = TMP / 'freeze.png'
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t}', '-i', ORIG, '-frames:v', '1', '-vf', 'scale=1080:1920', str(fr))
    p = TMP / f's{len(segs):02d}_freeze.mp4'
    nfr = round(dur * FPS)
    # garrafa por volta de x 0,48 · y 0,66 do quadro (31,0 s)
    vf = (f"zoompan=z='1+0.30*on/{nfr}':x='iw*0.48-iw/zoom/2':y='ih*0.64-ih/zoom/2':d={nfr}:s=1080x1920:fps=30,"
          + CRED + ',format=yuv420p')
    run('ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', str(fr), '-f', 'lavfi', '-i',
        f"sine=f=880:d=0.08,afade=t=out:d=0.08,apad=whole_dur={dur},volume=0.25",
        '-vf', vf, '-t', f'{dur}', *ENC, str(p))
    segs.append(p); META.append(('freeze', 0, dur))

HL_X = [[0.07, 0.676, 0.86, 0.066]]       # Krenko: «sendo X o número de Goblins que você controla.»
HL_MANTO = [[0.07, 0.633, 0.86, 0.028]]   # Grevas: «A criatura equipada tem ímpeto e manto.»
L = d['lines']; K1 = round(L[0]['start'] + L[0]['dur'] + 0.18, 3); K2 = round(L[1]['start'] - 0.12, 3)

# ---- linha do tempo (tempos do Reel original medidos na transcrição local + pausas do áudio, 28/11/2026) ----
# ---- CORTE B (30/11/2026, pedido do fundador): recompensa primeiro ----
# Burn indignado com a TV «6 MANAS = 1 GOBLIN» → o goblin solitário no vídeo real → como se chegou lá → Mana corrige.
L3a = round(L[2]['start'] - 0.2, 3); L3b = round(L[2]['start'] + L[2]['dur'] + 0.12, 3)
L2a = round(L[1]['start'] - 0.1, 3); L2b = round(min(L[1]['start'] + L[1]['dur'] + 0.1, L[2]['start'] - 0.03), 3)
L4a = round(L[3]['start'] + 0.05, 3)   # sem a cauda da fala 3 (legenda repetida)
kit_abre(L3a, L3b)                                                    # Burn: «Gastou seis manas pra fazer UM goblin?!» (TV: a conta)
orig(V(34.15), V(38.40), pip='murcha')                                # o Krenko com ímpeto vira: sai UM goblin · reação da mesa
insercao(V(13.50), V(15.10), [(0, 'cofre', None)], pip='hype')        # «Cofre de mana!»
insercao(V(18.70), V(19.85), [(0, 'petala', None)], pip='hype')       # «Pétala de lótus»
insercao(V(20.60), V(22.55), [(0, 'mox', None)], pip='hype')          # «Vou exilar isso daqui…»
insercao(V(29.25), V(30.65), [(0, 'krenko', None)], pip='aponta')     # «Krenko»
insercao(V(31.60), V(34.15), [(0, 'grevas', None), (0.9, 'grevas', HL_MANTO)], pip='aponta')  # «…botinha»
kit(L2a, L2b)                                                         # Mana: «Lê a carta. X é o número de Goblins…»
kit(L4a, KIT_FIM)                                                     # dobra · matar antes · manto · A/B · próxima correção · TV desliga

# fecho do scanner com a trilha do kit por baixo (como juntar_fecho.py)
dur_f = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUTRO]))
p = TMP / f's{len(segs):02d}_outro.mp4'
run('ffmpeg', '-y', '-loglevel', 'error', '-i', OUTRO, '-ss', f'{KIT_FIM}', '-t', f'{dur_f}', '-i', 'trilha_final.wav',
    '-map', '0:v', '-map', '1:a', '-vf', 'fps=30,format=yuv420p,setsar=1', '-af', f'afade=t=out:st={dur_f - 0.45:.3f}:d=0.45', *ENC, str(p))
segs.append(p); META.append(('outro', 0, dur_f))

# ---- áudio: música contínua por baixo de tudo (24/11/2026, pedido do fundador) ----
# Voz+sfx do kit vêm das faixas separadas (stems_kit.py); a música é uma só faixa contínua (musica.mp3),
# com o ducking do kit nos blocos da dupla e mais baixa (-18 dB) por baixo do vídeo do parceiro.
import numpy as np, pyloudnorm
SR = 44100
def wav(path, extra=()):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, *extra, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
durs = [float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_frames', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(x)])) / FPS for x in segs]
ini = np.r_[0, np.cumsum(durs)]; N = int(round(ini[-1] * SR))
vf = np.load('_stem_vf.npy'); gk = np.load('_stem_g.npy'); k = float(np.load('_stem_k.npy')[0])
vf = vf / k; gk = gk / k
orig_a = wav(str(TMP / 'orig.wav'))
meter = pyloudnorm.Meter(SR)
alvo = meter.integrated_loudness(vf[:int(d['T_SLAM'] * SR)])
orig_a *= 10 ** ((alvo - meter.integrated_loudness(orig_a)) / 20)     # narrador ao nível das vozes da dupla
voz = np.zeros((N, 2), np.float32); gm = np.zeros(N, np.float32)
REF = 0.42 / k; BAIXO = REF * 10 ** (-18 / 20); PAUSA = REF * 10 ** (-6 / 20)
for (tipo, a, b), t0, du in zip(META, ini, durs):
    s0 = int(round(t0 * SR)); n = int(round(du * SR)); sl = slice(s0, s0 + n)
    if tipo == 'kit':
        ka = int(round(a * SR)); seg = vf[ka:ka + n]; voz[s0:s0 + len(seg)] += seg; gg = gk[ka:ka + n]; gm[s0:s0 + len(gg)] = gg
    elif tipo == 'orig':
        oa = int(round(a * SR)); seg = orig_a[oa:oa + n]; voz[s0:s0 + len(seg)] += seg; gm[sl] = BAIXO
    elif tipo == 'freeze':
        tt = np.arange(int(0.08 * SR)) / SR; pop = (0.25 * np.sin(2 * np.pi * 880 * tt) * (1 - tt / 0.08)).astype(np.float32)
        voz[s0:s0 + len(pop)] += pop[:, None]; gm[sl] = PAUSA
    else:   # fecho do scanner: música cheia, desce no fim
        gm[sl] = REF * np.clip((t0 + du - (s0 + np.arange(n)) / SR) / 0.45, 0, 1)
w = int(0.25 * SR); gm = np.convolve(gm, np.ones(w) / w, 'same').astype(np.float32)   # rampas de 0,25 s entre blocos
gm[-int(0.45 * SR):] *= np.linspace(1, 0, int(0.45 * SR))
lc = [m for (m, t0) in zip(META, ini) if m[0] == 'kit'][-1]
t_kit4 = ini[[i for i, m in enumerate(META) if m[0] == 'kit'][-1]]
t_comenta = t_kit4 + (d['lines'][-1]['start'] - lc[1])
EPJ = json.load(open('episode.json')); STOP = EPJ['music']['stop_len']
inicio = 125.05 - t_comenta                       # parada seca da música na última fala (trilha.MUSIC_BREAK)
mus = wav('musica.mp3', ('-ss', f'{inicio:.3f}', '-t', f'{t_comenta:.3f}'))
t_pan = t_comenta + STOP                          # pancada (TV desliga) = T_SLAM do kit
hit = wav('musica.mp3', ('-ss', '126.30', '-t', f'{ini[-1] - t_pan + 1:.3f}'))
mus = np.concatenate([mus, np.zeros((int(round(t_pan * SR)) - len(mus), 2), np.float32), hit])[:N]
mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mix = voz + mus * gm[:, None]
mix /= np.max(np.abs(mix)) * 1.05
import wave
with wave.open(str(TMP / 'mix.wav'), 'wb') as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix * 32767).astype('<i2').tobytes())
print(f'música de {inicio:.2f}s · última fala a {t_comenta:.2f}s · narrador ajustado a {alvo:.1f} LUFS (pré-mistura)')

lst = TMP / 'lista.txt'; lst.write_text(''.join(f"file '{s.resolve()}'\n" for s in segs))
run('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-i', str(TMP / 'mix.wav'),
    '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.85:level=false',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30',
    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT)
print('ok', OUT)
