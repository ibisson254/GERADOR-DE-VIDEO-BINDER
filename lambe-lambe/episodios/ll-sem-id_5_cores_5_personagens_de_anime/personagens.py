"""Figuras de papel recortado (desenho original em SVG, feito à mão em código). Não copiam nem decalcam arte oficial.
Cada figura: 900×1150, fundo transparente. Uso: python3 personagens.py <pasta_saida>"""
import sys, os, math
from playwright.sync_api import sync_playwright
K = '#17110f'
def P(d, f='none', s=K, w=9, extra=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def poly(pts, f, w=9, s=K): return P('M' + ' L'.join(f'{x} {y}' for x, y in pts) + 'Z', f, s, w)
FACE = 'M302 430 C296 545 326 622 392 676 Q450 716 508 676 C574 622 604 545 598 430 C590 300 310 300 302 430Z'
def cabeca(pele, som, orelha=True):
    o = ''
    if orelha:
        for sx in (1, -1):
            t = f'translate({450} 0) scale({sx} 1) translate(-450 0)'
            o += f'<g transform="{t}">' + P('M304 478 C262 446 246 490 262 540 C272 578 296 590 314 572', pele) + P('M290 500 C274 500 276 536 292 548', 'none', K, 5) + '</g>'
    pesc = P('M378 640 L372 722 Q450 760 528 722 L522 640Z', som)
    return pesc + o + P(FACE, pele) + f'<clipPath id="f"><path d="{FACE}"/></clipPath><path clip-path="url(#f)" d="M290 300 H610 V430 Q590 414 560 432 Q520 404 480 426 Q440 400 400 428 Q350 404 330 430 Q310 420 290 440Z" fill="{som}" opacity=".75"/><path clip-path="url(#f)" d="M610 430 C604 560 570 640 480 700 L620 720 L640 430Z" fill="{som}" opacity=".55"/>'
def olho(x, y, cor, h=44, tilt=0, dirx=0, esp=1, meio=False, w=1.0):
    """olho grande de traço simples; esp=1 esquerdo, -1 direito"""
    lid = 'M-44 6 Q-20 -30 22 -24 Q40 -18 46 0'
    return (f'<g transform="translate({x} {y}) scale({esp*w} 1) rotate({tilt})">'
            f'<path d="M-40 8 Q-18 -26 22 -22 Q38 -14 42 4 Q30 {h*.72} 0 {h*.74} Q-30 {h*.7} -40 8Z" fill="#fff"/>'
            f'<ellipse cx="{4+dirx*esp}" cy="{h*.2}" rx="19" ry="{h*.56}" fill="{cor}" stroke="{K}" stroke-width="5"/>'
            f'<ellipse cx="{4+dirx*esp}" cy="{h*.22}" rx="8" ry="{h*.27}" fill="{K}"/><circle cx="{-4+dirx*esp}" cy="{h*.02}" r="7" fill="#fff"/>'
            + P(lid, 'none', K, 13) + P(f'M-22 {h*.74} Q2 {h*.86} 24 {h*.7}', 'none', K, 5) + '</g>')
def sobr(x, y, tilt, cor=K, esp=1, w=14, L=46): return f'<g transform="translate({x} {y}) scale({esp} 1) rotate({tilt})">' + P(f'M{-L} 6 Q0 -14 {L} 2', 'none', cor, w) + '</g>'
NARIZ = P('M452 560 L442 592 L456 594', 'none', K, 6)

SOBE = 85
def sobe(x): return f'<g transform="translate(0 {-SOBE})">{x}</g>'
def naruto():
    pele, som, am, amS = '#F8C79C', '#DE9A6C', '#FFD02B', '#E89B12'
    corpo = P('M60 1150 C70 930 150 850 330 800 L570 800 C750 850 830 930 840 1150Z', '#F47A1F')
    corpo += P('M60 1150 C70 930 150 850 300 808 L352 900 L300 1150Z', '#20232E') + P('M840 1150 C830 930 750 850 600 808 L548 900 L600 1150Z', '#20232E')
    corpo += P('M330 740 C300 780 296 820 318 880 L450 950 L582 880 C604 820 600 780 570 740 C540 800 360 800 330 740Z', '#fff') + P('M450 950 V1150', 'none', K, 9) + P('M330 870 Q450 960 570 870', 'none', '#c9c9d2', 8)
    corpo += '<circle cx="450" cy="1010" r="16" fill="#fff" stroke="#17110f" stroke-width="7"/>'
    atras = poly([(300,470),(205,560),(232,470),(120,470),(222,392),(92,330),(222,312),(130,170),(272,226),(262,66),(372,176),(440,20),(500,172),(626,50),(620,214),(764,150),(676,300),(806,322),(676,392),(782,470),(668,470),(696,560),(600,470)], am)
    somb = poly([(300,400),(238,440),(300,330),(360,300),(540,300),(606,330),(664,440),(600,400)], amS, 0)
    banda = P('M286 356 Q450 296 614 356 L612 442 Q450 384 288 442Z', '#2A4C9C') + P('M346 346 Q450 312 554 346 L552 420 Q450 388 348 420Z', '#C9D2DA') + P('M366 356 Q450 330 534 356', 'none', '#fff', 7)
    for x in (366, 534): banda += f'<circle cx="{x}" cy="{382}" r="6" fill="{K}"/>'
    fr = poly([(290,350),(246,300),(330,296),(316,236),(398,284),(442,206),(480,284),(560,230),(566,296),(652,296),(610,352),(560,322),(450,300),(340,322)], am)
    olhos = olho(374, 512, '#2F8FE0', 50, 4, 0, 1) + olho(526, 512, '#2F8FE0', 50, 4, 0, -1) + sobr(374, 462, 12, '#B87408') + sobr(526, 462, 12, '#B87408', -1)
    big = ''.join(P(d, 'none', K, 6) for d in ('M308 560 L352 572','M308 588 L350 592','M316 618 L354 610','M592 560 L548 572','M592 588 L550 592','M584 618 L546 610'))
    boca = P('M388 606 Q450 626 512 606 Q500 676 450 680 Q400 676 388 606Z', '#8C1F1F') + P('M394 610 Q450 630 506 610 L500 630 Q450 644 400 630Z', '#fff', K, 5) + '<path d="M420 664 Q450 644 480 664 Q450 684 420 664Z" fill="#E8686A"/>'
    return atras + sobe(corpo) + cabeca(pele, som) + somb + big + olhos + NARIZ + boca + banda + fr

def senku():
    pele, som, br, brS, vd = '#F3CDAA', '#D49E77', '#F1EFD9', '#CFCDA6', '#4FA34A'
    # cabelo para cima, pontas verdes
    pts = [(296,440),(196,400),(262,352),(120,250),(268,276),(150,96),(320,200),(290,-10),(400,150),(470,-60),(516,150),(640,-20),(592,196),(766,90),(642,276),(792,252),(640,352),(706,404),(604,440)]
    cab = poly(pts, br)
    tips = ''
    for (a, b, c) in ((4,3,5),(1,0,2),(7,6,8),(9,8,10),(11,10,12),(13,12,14),(15,14,16)):
        p = pts[a] if a not in (4,) else (150,96)
        pass
    for i in (3, 5, 7, 9, 11, 13, 15):
        x, y = pts[i]; (x0, y0), (x1, y1) = pts[i-1], pts[i+1]; k = .42
        a = (x+(x0-x)*k, y+(y0-y)*k); b = (x+(x1-x)*k, y+(y1-y)*k); m = ((a[0]+b[0])/2+(x-(a[0]+b[0])/2)*.3, (a[1]+b[1])/2+(y-(a[1]+b[1])/2)*.3)
        tips += poly([(x, y), a, m, b], vd)
    fr = poly([(300,452),(276,330),(350,282),(450,262),(550,282),(624,330),(600,452),(566,350),(520,420),(500,336),(450,372),(400,336),(380,420),(334,350)], br)
    mecha = poly([(330,330),(268,470),(226,640),(290,560),(330,420)], br) + poly([(570,330),(632,470),(674,640),(610,560),(570,420)], br)
    mecha += poly([(226,640),(250,540),(268,560),(290,560)], vd) + poly([(674,640),(650,540),(632,560),(610,560)], vd)
    corpo = P('M80 1150 C90 930 170 850 340 800 L560 800 C730 850 810 930 820 1150Z', '#D9C08F') + P('M340 800 L450 960 L560 800 L600 830 L470 1040 L430 1040 L300 830Z', '#B08B52')
    corpo += P('M430 1040 L400 1150 M470 1040 L500 1150', 'none', K, 9)
    corpo += '<g transform="rotate(-8 240 1030)"><text x="132" y="1050" font-family="Caveat Brush,CB" font-size="74" fill="#17110f">E=mc²</text></g>'
    rach = ''.join(P(d, 'none', K, 8) for d in ('M356 436 L372 398 L360 372 L380 330', 'M544 436 L528 398 L540 372 L520 330'))
    olhos = olho(374, 514, '#C2342C', 42, 10, 5, 1) + olho(526, 514, '#C2342C', 42, 10, 5, -1) + sobr(374, 462, 16, '#6E7A4B') + sobr(526, 458, -2, '#6E7A4B', -1)
    boca = P('M402 632 Q470 652 520 606', 'none', K, 9) + P('M508 600 L530 612', 'none', K, 7)
    # mão com balão de ensaio
    fl = '<g transform="translate(690 830) rotate(10)">' + P('M-26 -150 L-26 -60 L-104 90 Q-112 124 -76 126 L76 126 Q112 124 104 90 L26 -60 L26 -150Z', '#E9F6FF') + P('M-62 10 L62 10 L104 90 Q112 124 76 126 L-76 126 Q-112 124 -104 90Z', '#2D9BF0') + P('M-38 -152 H38', 'none', K, 16) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{K}" stroke-width="5"/>' for x, y, r in ((-30,60,14),(24,84,18),(8,36,10),(4,-90,11),(-6,-190,16),(26,-226,11))) + '</g>'
    mao = P('M610 1150 C610 1040 640 990 690 976 L760 980 C800 1000 830 1060 830 1150Z', '#D9C08F') + P('M640 960 C630 900 670 896 690 912 C720 890 770 900 762 940 C780 960 770 1000 740 1006 L668 1006 C642 1000 636 980 640 960Z', pele)
    return cab + tips + sobe(corpo) + cabeca(pele, som) + rach + olhos + NARIZ + boca + fr + mecha + sobe(fl + mao)

def light():
    pele, som, cb, cbS = '#F4D2B4', '#C98F74', '#9A5B2B', '#6B3A18'
    atras = P('M270 520 C216 360 262 190 450 176 C640 190 686 360 630 520 L600 560 L300 560Z', cbS)
    corpo = P('M70 1150 C80 930 170 850 350 800 L550 800 C730 850 820 930 830 1150Z', '#C8A26B') + P('M350 800 L450 940 L550 800 L520 770 L380 770Z', '#fff') + P('M350 800 L330 870 L420 960 L450 940Z', '#fff') + P('M550 800 L570 870 L480 960 L450 940Z', '#fff')
    corpo += P('M424 930 L476 930 L490 980 L470 1150 L430 1150 L410 980Z', '#A81E22') + P('M330 870 L250 850 L300 1000 L430 1150', 'none', K, 9) + P('M570 870 L650 850 L600 1000 L470 1150', 'none', K, 9)
    sombra = '<path clip-path="url(#f)" d="M450 300 L620 300 L620 720 L450 720 L470 600 L438 560Z" fill="#8E4A3E" opacity=".72"/>'
    olhos = olho(374, 516, '#7A3E1C', 34, 10, 6, 1) + olho(526, 516, '#FF2A1F', 34, 10, 6, -1) + sobr(374, 470, 16, cbS) + sobr(526, 470, 16, cbS, -1)
    boca = P('M396 640 Q456 652 512 622', 'none', K, 9)
    fr = P('M262 540 C206 350 280 170 450 160 C630 170 700 350 638 540 C634 470 616 420 590 384 C588 430 578 456 560 480 C562 430 548 396 520 360 C512 410 490 446 452 476 C462 420 452 384 436 356 C420 410 392 446 356 470 C364 430 358 404 346 380 C312 420 276 470 262 540Z', cb)
    fr += P('M330 250 Q400 200 470 210', 'none', '#C98645', 12) + P('M520 226 Q580 256 600 310', 'none', '#C98645', 10)
    cad = '<g transform="translate(236 960) rotate(-9)">' + P('M-150 -190 H130 V190 H-150Z', '#121014', K, 9) + P('M130 -178 L150 -166 V204 L130 190Z', '#F2EDE2') + P('M-126 -190 V190', 'none', '#3b3640', 6) + f'<text x="4" y="-40" text-anchor="middle" font-family="Caveat Brush,CB" font-size="58" fill="#F2EDE2">caderno</text><text x="4" y="24" text-anchor="middle" font-family="Caveat Brush,CB" font-size="58" fill="#F2EDE2">do Light</text></g>'
    mao = P('M330 1010 C380 990 420 1010 410 1040 C424 1060 414 1084 396 1086 C400 1110 376 1124 350 1118 L320 1110Z', pele)
    mac = '<g transform="translate(690 890)">' + P('M0 -60 C-40 -96 -112 -74 -104 10 C-96 84 -44 116 0 92 C44 116 96 84 104 10 C112 -74 40 -96 0 -60Z', '#D3202A') + P('M0 -58 C0 -92 10 -112 30 -126', 'none', K, 12) + P('M16 -96 C40 -130 84 -122 92 -104 C70 -80 36 -80 16 -96Z', '#3F9142', K, 7) + P('M-70 -20 Q-66 -46 -44 -52', 'none', '#fff', 12) + '</g>'
    mm = P('M600 1150 C600 1040 620 1010 650 1000 L740 1000 C790 1010 810 1060 814 1150Z', '#C8A26B') + P('M590 950 C592 984 640 1022 692 1020 C750 1020 790 984 790 950 C800 1000 780 1050 740 1058 L640 1058 C604 1050 584 1000 590 950Z', pele)
    return atras + sobe(corpo) + cabeca(pele, som) + sombra + olhos + NARIZ + boca + fr + sobe(cad + mao + mac + mm)

def tanjiro():
    pele, som, cb, pt = '#F6CDA6', '#D99A74', '#3A1518', '#A62A2C'
    pts = [(290,560),(222,600),(244,520),(166,500),(232,440),(150,370),(244,350),(196,232),(300,268),(320,150),(400,226),(470,120),(516,224),(620,152),(610,268),(716,236),(664,350),(752,372),(670,440),(736,500),(658,520),(680,600),(610,560)]
    atras = poly(pts, cb)
    for i in (1,3,5,7,9,11,13,15,17,19,21):
        x, y = pts[i]; (x0,y0),(x1,y1) = pts[i-1], pts[i+1]; k=.45
        atras += poly([(x,y),(x+(x0-x)*k,y+(y0-y)*k),(x+(x1-x)*k,y+(y1-y)*k)], pt)
    ombro = 'M50 1150 C60 930 150 850 330 800 L570 800 C750 850 840 930 850 1150Z'
    xad = ''.join(f'<rect x="{x*86}" y="{780+y*86}" width="86" height="86" fill="{"#1E8F6A" if (x+y)%2 else "#15181a"}"/>' for x in range(11) for y in range(5))
    corpo = f'<clipPath id="h"><path d="{ombro}"/></clipPath><g clip-path="url(#h)">{xad}</g>' + P(ombro) + P('M330 800 L372 770 L528 770 L570 800 L520 1150 L380 1150Z', '#23242C') + P('M372 770 L450 900 L528 770', 'none', '#fff', 14) + P('M450 900 V1150', 'none', '#fff', 8) + P('M330 800 L380 1150 M570 800 L520 1150', 'none', K, 10)
    cic = P('M430 340 C420 372 378 386 362 416 C350 400 346 384 352 362 C372 352 380 330 400 326Z', '#8E2B26', K, 6)
    olhos = olho(374, 516, '#8E2430', 54, 0, 0, 1) + olho(526, 516, '#8E2430', 54, 0, 0, -1) + sobr(374, 458, -10, cb) + sobr(526, 458, -10, cb, -1)
    boca = P('M404 622 Q450 660 496 622', 'none', K, 9) + '<ellipse cx="336" cy="590" rx="26" ry="13" fill="#EE8E78" opacity=".7"/><ellipse cx="564" cy="590" rx="26" ry="13" fill="#EE8E78" opacity=".7"/>'
    fr = poly([(294,440),(262,330),(330,262),(450,236),(570,262),(638,330),(606,440),(584,360),(556,384),(530,318),(482,352),(462,300),(440,318),(420,302),(392,330),(350,330),(318,372)], cb)
    br = ''
    for x in (262, 638):
        br += P(f'M{x} 586 V622', 'none', K, 6) + f'<rect x="{x-27}" y="622" width="54" height="112" rx="5" fill="#fff" stroke="{K}" stroke-width="8"/><circle cx="{x}" cy="664" r="17" fill="#D3202A"/>' + P(f'M{x-20} 712 Q{x} 692 {x+20} 712', 'none', K, 5)
    return atras + sobe(corpo) + cabeca(pele, som) + cic + olhos + NARIZ + boca + fr + br

def goku():
    pele, som, cb = '#F5C592', '#D08F5C', '#16151b'
    atras = P('M306 540 C262 520 250 480 262 440 C210 470 150 474 96 452 C160 430 190 400 206 366 C140 366 76 336 34 280 C110 296 160 286 206 262 C170 210 156 150 170 80 C214 150 268 180 330 190 C340 100 390 20 486 -50 C476 30 496 90 540 150 C580 100 640 66 716 60 C676 110 664 160 672 216 C730 190 790 196 850 232 C786 246 744 280 726 326 C776 336 816 366 836 414 C780 396 730 400 690 420 C700 460 690 510 640 548 C620 556 606 550 600 530Z', cb)
    atras += ''.join(P(d, 'none', '#4d4d70', 12) for d in ('M110 318 Q190 326 250 304', 'M200 170 Q250 226 316 244', 'M440 40 Q420 120 440 190', 'M660 100 Q606 146 596 212', 'M776 238 Q710 250 670 300'))
    corpo = P('M20 1150 C30 940 130 852 330 790 L570 790 C770 852 870 940 880 1150Z', '#F26A1B') + P('M330 790 L450 1000 L570 790 L530 750 L370 750Z', '#1F4FA8') + P('M372 770 Q450 860 528 770 L520 740 L380 740Z', som, K, 8)
    corpo += P('M330 790 C300 900 360 1040 450 1150 M570 790 C600 900 540 1040 450 1150', 'none', K, 10) + P('M20 1150 C24 1030 60 950 120 905 L190 1150Z', '#1F4FA8') + P('M880 1150 C876 1030 840 950 780 905 L710 1150Z', '#1F4FA8') + P('M210 960 Q250 1040 236 1150 M690 960 Q650 1040 664 1150', 'none', '#B8450A', 8)
    olhos = olho(374, 514, '#1b1b22', 42, 14, 0, 1) + olho(526, 514, '#1b1b22', 42, 14, 0, -1) + sobr(374, 462, 20, K, 1, 20) + sobr(526, 462, 20, K, -1, 20)
    boca = P('M384 612 Q452 634 524 596 Q516 668 456 676 Q404 670 384 612Z', '#fff') + P('M394 640 Q456 656 516 626', 'none', K, 5)
    fr = P('M300 462 C262 380 268 300 340 262 C420 226 520 228 576 266 C640 310 640 390 602 462 C602 420 592 384 566 352 C566 390 556 416 536 446 C528 402 512 366 484 336 C486 390 474 430 446 474 C436 420 428 380 410 340 C400 376 384 400 356 424 C358 392 354 372 342 350 C318 380 304 420 300 462Z', cb)
    return atras + sobe(corpo) + cabeca(pele, som) + olhos + NARIZ + boca + fr

FIG = dict(naruto=naruto, senku=senku, light=light, tanjiro=tanjiro, goku=goku)
PONTOS = '<defs><pattern id="ht" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><circle cx="6" cy="6" r="2.6" fill="#17110f"/></pattern><linearGradient id="gm" x1="0" y1="0" x2="1" y2="1"><stop offset=".45" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>'
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    fonte = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else ''
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1000, 'height': 1300})
        for n, f in FIG.items():
            h = os.path.join(out, n + '.html')
            open(h, 'w').write(f"<style>@font-face{{font-family:CB;src:url('file://{fonte}')}}body{{margin:0;background:transparent}}</style><svg id=s width=1000 height=1300 viewBox='-50 -90 1000 1300'>{PONTOS}{f()}</svg>")
            pg.goto('file://' + os.path.abspath(h)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
            pg.locator('#s').screenshot(path=os.path.join(out, n + '.png'), omit_background=True); os.remove(h)
        b.close()
