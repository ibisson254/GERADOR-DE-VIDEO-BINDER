"""Locução local, zero créditos: Kokoro-82M v1.0 (Apache-2.0), voz pt-BR, por sherpa-onnx. Uso: python3 voz.py <modelo> <pasta> [sid]"""
import sherpa_onnx as so, soundfile as sf, sys, os, json, numpy as np
# (id, texto do ecrã/roteiro, grafia para a voz, velocidade)
F = [
 ('h1', 'Cinco cores de Magic: The Gathering', 'Cinco cores de Médjic, dê Guéderin,', 1.13),
 ('h2', 'e cinco personagens de anime', 'e cinco personagens de animê', 1.13),
 ('h3', 'que combinam com suas respectivas personalidades.', 'que combinam com suas respectivas personalidades.', 1.16),
 ('h4', 'Mas o último ganha de todos eles!', 'Mas o último, ganha de todos eles!', 1.08),
 ('n1', 'Vermelho é o Naruto!', 'Vermelho, é o Naruto!', 1.1),
 ('n2', 'Grita, chora, cai, levanta… e grita de novo.', 'Grita, chora, cai, levanta, e grita de novo!', 1.12),
 ('n3', 'E desistir? Ele nem sabe o que é isso.', 'E desistir? Ele nem sabe o que é isso!', 1.14),
 ('s1', 'O mundo inteiro virou pedra. E o que fez o Senku?', 'O mundo inteiro virou pedra. E o que fez o Sencu?', 1.14),
 ('s2', 'Ciência!', 'Ciência!', .85),
 ('s3', 'Azul resolve tudo com a cabeça.', 'Azul resolve tudo com a cabeça.', 1.0),
 ('l1', 'Agora, dê um caderno pro Light Yagami…', 'Agora, dê um caderno pro Láit Iagâmi.', 1.08),
 ('l2', 'e ele já quer mandar no mundo.', 'E ele já quer mandar no mundo!', 1.1),
 ('l3', 'Preto é isso: poder, custe o que custar.', 'Preto é isso: poder, custe o que custar.', 1.08),
 ('t1', 'Já o Tanjiro tem pena até do demônio que derrotou.', 'Já o Tandjíro, tem pena até do demônio que derrotou.', 1.12),
 ('t2', 'Branco protege todo mundo.', 'Branco protege todo mundo.', 1.1),
 ('t3', 'Até pra quem não merece.', 'Até pra quem não merece.', 1.03),
 ('q1', 'Agora, a última…', 'Agora, a última.', 1.0),
 ('q2', 'O verde é crescimento, instinto e evolução.', 'O verde é crescimento, instinto, e evolução.', 1.03),
 ('q3', 'Quem combina com isso? Alguém que sempre acha um jeito de superar os próprios limites.', 'Quem combina com isso? Alguém que sempre acha um jeito, de superar os próprios limites.', 1.12),
 ('g1', 'Goku!', 'Gôku!', .95),
 ('g2', 'E por que ele ganha de todos? Porque o verde cresce todo turno.', 'E por que ele ganha de todos? Porque o verde, cresce todo turno!', 1.1),
 ('g3', 'E o Goku também.', 'E o Gôku também.', 1.04),
 ('c1', 'E você, é qual dos cinco?', 'E você, é qual dos cinco?', 1.08),
 ('c2', 'Comenta, e marca aquele amigo que é igualzinho!', 'Comenta, e marca aquele amigo que é igualzinho!', 1.1),
]
def motor(d):
    k = so.OfflineTtsKokoroModelConfig(model=d+'/model.onnx', voices=d+'/voices.bin', tokens=d+'/tokens.txt', data_dir=d+'/espeak-ng-data', lang='pt-br')
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=k, num_threads=4)))
def apara(x, sr, lim=.012):
    e = np.where(np.abs(x) > lim)[0]; a, b = max(0, e[0]-int(.02*sr)), min(len(x), e[-1]+int(.06*sr)); x = x[a:b].copy()
    n = int(.008*sr); x[:n] *= np.linspace(0, 1, n); m = int(.03*sr); x[-m:] *= np.linspace(1, 0, m); return x
if __name__ == '__main__':
    t = motor(sys.argv[1]); out = sys.argv[2]; sid = int(sys.argv[3]) if len(sys.argv) > 3 else 43; os.makedirs(out, exist_ok=True); D = {}
    for i, _, v, vel in F:
        a = t.generate(v, sid=sid, speed=vel * 1.12); x = apara(np.array(a.samples, np.float32), a.sample_rate); sf.write(f'{out}/{i}.wav', x, a.sample_rate); D[i] = round(len(x)/a.sample_rate, 3)
    json.dump(D, open(f'{out}/dur.json', 'w'), indent=1); print(sid, round(sum(D.values()), 1), D)
