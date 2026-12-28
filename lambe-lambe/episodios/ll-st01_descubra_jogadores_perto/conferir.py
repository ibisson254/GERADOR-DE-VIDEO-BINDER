"""Prévia de celular e contact sheet. Uso: python3 conferir.py <final.png> <previa.jpg> <contact.jpg> <previa_celular.jpg>"""
import sys, cv2, numpy as np
a = cv2.imread(sys.argv[1]); H, W = a.shape[:2]; assert (W, H) == (1080, 1920)
cv2.imwrite(sys.argv[2], a, [1, 95]); cel = cv2.resize(a, (390, 693), interpolation=cv2.INTER_AREA); cv2.imwrite(sys.argv[4], cel, [1, 95])
F = 0
def tx(im, s, x, y, k=.8, c=(40, 40, 40), e=2): cv2.putText(im, s, (x, y), cv2.FONT_HERSHEY_SIMPLEX, k, c, e, cv2.LINE_AA)
z = a.copy(); o = z.copy(); cv2.rectangle(o, (0, 0), (W, 250), (60, 60, 60), -1); cv2.rectangle(o, (0, 1580), (W, H), (60, 60, 60), -1)
cv2.rectangle(o, (0, 250), (72, 1580), (60, 60, 60), -1); cv2.rectangle(o, (1008, 250), (W, 1580), (60, 60, 60), -1); z = cv2.addWeighted(o, .6, z, .4, 0)
cv2.rectangle(z, (548, 1490), (1006, 1576), (255, 90, 0), 5); tx(z, 'AREA DO LINK LIVRE', 590, 1546, 1.1, (200, 60, 0), 3); tx(z, 'INTERFACE 250 px', 340, 140, 1.4, (255, 255, 255), 3); tx(z, 'INTERFACE 340 px', 340, 1760, 1.4, (255, 255, 255), 3)
s = a.copy(); cv2.rectangle(s, (30, 40), (1050, 46), (255, 255, 255), -1); cv2.circle(s, (84, 118), 40, (230, 230, 230), -1); tx(s, 'binder_vision', 140, 132, 1.2, (255, 255, 255), 3)
cv2.rectangle(s, (556, 1492), (998, 1574), (255, 255, 255), -1); tx(s, 'Baixar o BINDER Vision', 578, 1544, 1.05, (200, 90, 0), 3)
cv2.rectangle(s, (40, 1770), (860, 1880), (255, 255, 255), 3); tx(s, 'Enviar mensagem', 90, 1840, 1.2, (255, 255, 255), 3)
q = np.full((1130, 2130, 3), 240, np.uint8)
def por(im, x, w, nome):
    h = int(w * 16 / 9); q[70:70 + h, x:x + w] = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA); tx(q, nome, x, 48)
por(a, 30, 580, 'Peca inteira'); por(z, 640, 580, 'Zona segura e area do link'); por(s, 1250, 390, 'Celular (interface simulada)'); por(a, 1680, 180, 'Miniatura'); por(a, 1890, 100, '100 px')
r = cv2.resize(a[830:950, 620:1020], (840, 252), interpolation=cv2.INTER_CUBIC); q[820:1072, 1250:2090] = r; tx(q, 'Credito ampliado', 1250, 805)
cv2.imwrite(sys.argv[3], q, [1, 93])
