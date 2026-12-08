"""MB-REACT01 · scanner limpo: apaga o estado interno «BUSCANDO… aguardando texto legível…» e a mancha do rótulo antigo
em cada quadro composto pelo scan_comp.py (zona da câmara acima da carta: inpaint + desfoque forte, bordas suaves).
Uso: python3 limpa_scan.py <pasta_scan>"""
import sys, glob, cv2, numpy as np
for f in sorted(glob.glob(f"{sys.argv[1]}/*.png")):
    im = cv2.imread(f); x0, y0, x1, y1 = 192, 160, 884, 466
    m = np.zeros(im.shape[:2], np.uint8)
    cv2.rectangle(m, (225, 160), (330, 182), 255, -1); cv2.rectangle(m, (322, 205), (760, 310), 255, -1); cv2.rectangle(m, (335, 365), (745, 475), 255, -1)
    ip = cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA)
    bl = cv2.GaussianBlur(ip, (0, 0), 28)
    a = np.zeros(im.shape[:2], np.float32); a[y0:y1, x0:x1] = 1; a = cv2.GaussianBlur(a, (0, 0), 10)[..., None]
    a[y1 - 4:, :] = 0
    out = (bl * a + im * (1 - a)).astype(np.uint8)
    cv2.imwrite(f, out)
print("ok")
