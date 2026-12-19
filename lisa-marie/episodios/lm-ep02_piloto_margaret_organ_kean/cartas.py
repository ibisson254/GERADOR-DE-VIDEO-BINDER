"""Descarrega do Scryfall as 5 cartas do LM-EP02 (PNG 745×1040, não versionados) com a ferramenta comum.
uso: python3 -I cartas.py PASTA"""
import os, subprocess, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
CARTAS = ["Lion's Eye Diamond|MIR|307", "Ivory Tower|ATQ|53", "Autumn Willow|HML|83", "Tranquility|TMP|261",
          "Sygg's Command|ECL|244"]
sys.exit(subprocess.call([sys.executable, '-I', os.path.join(RAIZ, 'comum', 'ferramentas', 'cartas.py'), sys.argv[1]] + CARTAS))
