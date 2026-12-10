#!/usr/bin/env python3
"""Testes de comum/ferramentas/crescimento.py (só biblioteca padrão + PyYAML)."""
import copy
import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crescimento as c  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]


def linha(**kw):
    base = dict(snapshot='2026-12-10', publicado_em='2026-12-01', shortcode='X1', id_editorial='MB-EP01',
                confianca_id='alta', frente='Mana & Burn', formato='combo', duracao_s='40', plays='1000',
                curtidas='30', comentarios='5', legenda_inicio='', notas='')
    base.update(kw)
    return base


def gravar(tmp, linhas):
    cam = Path(tmp) / '2026-12-10_reels.csv'
    with open(cam, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=c.COLS_PUBLICO)
        w.writeheader()
        w.writerows(linhas)
    return cam


class A_Repositorio(unittest.TestCase):
    def test_snapshots_e_matriz_validos(self):
        self.assertEqual(c.main(['validar']), 0)

    def test_matriz_tem_os_campos(self):
        for e in c.ler_experimentos(RAIZ):
            self.assertEqual(c.validar_experimentos([e]), [], e.get('id'))


class B_Publico(unittest.TestCase):
    def test_peca_jovem_fica_fora_da_mediana(self):
        ls = [linha(shortcode='a'), linha(shortcode='b', publicado_em='2026-12-09', plays='99999')]
        grupos, excl = c.resumo_publico(ls, 'frente', 7)
        self.assertEqual(grupos[0]['n'], 1)
        self.assertEqual(grupos[0]['plays_med'], 1000)
        self.assertEqual(len(excl), 1)

    def test_taxas_por_mil(self):
        grupos, _ = c.resumo_publico([linha()], 'frente', 0)
        self.assertAlmostEqual(grupos[0]['curt_mil'], 30.0)
        self.assertAlmostEqual(grupos[0]['com_mil'], 5.0)

    def test_colisao_no_mesmo_dia(self):
        ls = [linha(shortcode='a'), linha(shortcode='b', plays='10')]
        col = c.colisoes(ls)
        self.assertIn('2026-12-01', col)
        self.assertEqual(col['2026-12-01'][0]['shortcode'], 'a')

    def test_valida_publicado_depois_do_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            cam = gravar(tmp, [linha(publicado_em='2026-12-11')])
            self.assertTrue(any('depois do snapshot' in e for e in c.validar_publico(cam)))

    def test_valida_shortcode_repetido(self):
        with tempfile.TemporaryDirectory() as tmp:
            cam = gravar(tmp, [linha(), linha()])
            self.assertTrue(any('repetido' in e for e in c.validar_publico(cam)))

    def test_valida_plays_vazio(self):
        with tempfile.TemporaryDirectory() as tmp:
            cam = gravar(tmp, [linha(plays='')])
            self.assertTrue(any('plays inválido' in e for e in c.validar_publico(cam)))


class C_Experimentos(unittest.TestCase):
    def base(self):
        return copy.deepcopy(c.ler_experimentos(RAIZ)[0])

    def test_campo_em_falta(self):
        e = self.base()
        del e['controlo']
        self.assertTrue(any('controlo' in x for x in c.validar_experimentos([e])))

    def test_estado_invalido(self):
        e = self.base()
        e['estado'] = 'vencedor'
        self.assertTrue(any('estado' in x for x in c.validar_experimentos([e])))

    def test_uma_variavel_so(self):
        e = self.base()
        e['variavel'] = ['abertura', 'duração']
        self.assertTrue(any('mais de uma variável' in x for x in c.validar_experimentos([e])))

    def test_id_repetido(self):
        e = self.base()
        self.assertTrue(any('repetido' in x for x in c.validar_experimentos([e, copy.deepcopy(e)])))


if __name__ == '__main__':
    unittest.main(verbosity=1)
