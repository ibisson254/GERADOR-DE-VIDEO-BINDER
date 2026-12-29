#!/usr/bin/env python3
"""Regressão da regra de 29/12/2026 (nucleo/DECISOES.md): a Vitrine usa só a VOZ IBISSON e manaburn/musica.mp3,
e o Sofá e o Paradoxo ficam com as vozes e a trilha que já tinham. Uso: python3 -I comum/qc/test_vitrine_voz.py"""
import json, os, pathlib, re, sys, unittest
import yaml
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ler = lambda p: pathlib.Path(RAIZ, p).read_text(encoding="utf-8")
def _manaburn():
    d = yaml.safe_load(ler("series.yaml")); s = d["series"] if isinstance(d, dict) and "series" in d else d
    return next(x for x in s if x["slug"] == "manaburn")
MB = _manaburn(); VI = MB["formatos"]["vitrine"]; VID = "oS20b1i76568OLHHI5St"

class Vitrine(unittest.TestCase):
    def test_narrador_unico(self):
        self.assertEqual(list(VI["vozes"]), ["ibisson"]); v = VI["vozes"]["ibisson"]
        self.assertEqual((v["voice_id"], v["modelo"], v["atempo"]), (VID, "eleven_v4", 1.0))
    def test_trilha_unica_e_presente(self):
        self.assertEqual([t["ficheiro"] for t in VI["trilha"]], ["manaburn/musica.mp3"])
        self.assertGreater(os.path.getsize(os.path.join(RAIZ, "manaburn/musica.mp3")), 1_000_000)
    def test_mistura(self):
        self.assertEqual(VI["mix"], {"musica_lufs_pausas": -22, "musica_db_abaixo_voz_min": 20, "master_lufs": -14, "pico_dbtp_max": -1})
    def test_vitrines_novas_so_ibisson(self):
        base = os.path.join(RAIZ, "manaburn/vitrine")
        for p in sorted(os.listdir(base)):
            f = f"manaburn/vitrine/{p}/audio/words.json"
            if re.match(r"\d\d-", p) and int(p[:2]) >= 6 and os.path.exists(os.path.join(RAIZ, f)):
                self.assertEqual(list(json.loads(ler(f))), ["ibisson"], p)

class SofaEParadoxo(unittest.TestCase):
    def test_vozes_de_origem(self):
        self.assertEqual(MB["vozes"], {
            "burn": {"fornecedor": "elevenlabs", "nome": "Talis - Natural, Descontraído, Real", "voice_id": None, "modelo": "eleven_v4", "atempo": 1.06},
            "mana": {"fornecedor": "elevenlabs", "nome": "Erik - Calmo e Introspectivo", "voice_id": None, "modelo": "eleven_v4", "atempo": 1.12}})
    def test_trilha_de_origem(self):
        self.assertEqual([(t["nome"], t["ficheiro"]) for t in MB["trilha"]], [("midnight_throttle", "manaburn/musica.mp3"), ("concrete_teeth", None)])
    def test_ibisson_nao_entra_no_sofa_nem_no_paradoxo(self):
        for p in ("padroes/sofa/PADRAO.md", "padroes/sofa/QC.md", "padroes/sofa/FICHA_MODELO.md", "manaburn/paradoxo_v3/PROMPT.md"):
            self.assertNotIn("VOZ IBISSON", ler(p), p); self.assertNotIn(VID, ler(p), p)

if __name__ == "__main__": unittest.main(argv=[sys.argv[0]])
