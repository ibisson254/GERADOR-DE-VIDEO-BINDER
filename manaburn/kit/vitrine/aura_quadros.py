"""Aura da Vitrine para o plano de prova do Sofá (MB-EP39 v2): quadros só com a aura e a sombra (sem a carta), a metade do tamanho.
Mesmo componente da Vitrine (aura_carta.AuraCarta), a carta entra por cima no index.html (EP.prova.aura).
Uso: python3 aura_quadros.py <saida> <n> <fps> tipo=carta.png:seed ...
Multicolor (MB-EP40): nome@azul+preto+branco=carta.png:seed → ficheiros nome_000.webp…"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from aura_carta import AuraCarta
from PIL import Image
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); n, fps = int(sys.argv[2]), float(sys.argv[3])
for a in sys.argv[4:]:
    tipo, r = a.split('='); png, seed = r.rsplit(':', 1); nome, tipo = tipo.split('@') if '@' in tipo else (tipo, tipo)
    A = AuraCarta(png, tipo, 920, seed=int(seed)); A.carta = Image.new('RGBA', A.carta.size, (0, 0, 0, 0))
    for i in range(n): A.camada(i / fps, 1.0).resize((A.W // 2, A.H // 2), Image.BILINEAR).save(out / f'{nome}_{i:03d}.webp', quality=82, method=2)
    print(nome, n)
