"""Calcula tudo o que o relatorio por source precisa, a partir de data/historico.json.

Uso:  python -I scripts/calc.py 11/12,12/12,13/12 [--meta160 160] [--hist data/historico.json]
Antes de rodar, acrescente ao historico.json os dias novos (formato na chave _nota).
O dia anterior ao primeiro dia pedido tambem precisa estar no historico (comparacao dia a dia).

Saida: por dia e por source (receita, variacao, impressoes, eCPM, MR, RPMS e % da meta,
metodo de sessoes unicas), atingimento ponderado, projeto, rebid, janela de 7 dias,
series e (se houver) comparativo do fim de semana contra o anterior.
"""
import json
import os
import sys

aqui = os.path.dirname(os.path.abspath(__file__))
hist_path = os.path.join(os.path.dirname(aqui), 'data', 'historico.json')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
if '--hist' in sys.argv:
    hist_path = sys.argv[sys.argv.index('--hist') + 1]
H = json.load(open(hist_path, encoding='utf-8'))['dias']
dias = args[0].split(',')
T = {'meta': 160, 'rcs': 230, 'welcomedrip': 105, 'pushalert': 50, 'wpp': 90, 'everinbox': 65}
PROJ = 120
# nome da source no GAM/Mesh -> chave curta
ALIAS = {'rcs': 'rcs'}
srcs = list(T)
ordem = sorted(H, key=lambda d: (d[3:5], d[0:2]))


def prev(d):
    i = ordem.index(d)
    return ordem[i - 1]


def rev(d, s): return H[d]['raw'][s][0]
def ss(d, s): return H[d]['ss'][s]
def rpms(d, s): return rev(d, s) / ss(d, s) * 1000
def pct(d, s): return rpms(d, s) / T[s] * 100


def wsum(d):
    return sum(rev(d, s) for s in srcs), sum(T[s] * ss(d, s) / 1000 for s in srcs)


for d in dias:
    p = prev(d)
    print('== %s vs %s ==' % (d, p))
    for s in srcs:
        r, i, q, m = H[d]['raw'][s]
        pr = H[p]['raw'][s]
        linha = '%-12s rev %.2f (%+.1f%%) imp %d (%+.1f%%) req %d (%+.1f%%) MR %.2f (ant %.2f) | rpms %.2f (%.1f%%) | ecpm %.2f (ant %.2f %+.1f%%)' % (
            s, r, (r / pr[0] - 1) * 100, i, (i / pr[1] - 1) * 100, q, (q / pr[2] - 1) * 100, m, pr[3],
            rpms(d, s), pct(d, s), r / i * 1000, pr[0] / pr[1] * 1000, ((r / i) / (pr[0] / pr[1]) - 1) * 100)
        if 'us' in H[d]:
            u = H[d]['us'][s]
            linha += ' | unicas %.2f (%.1f%%)' % (r / u * 1000, r / u * 1000 / T[s] * 100)
        linha += ' | gap %.2f' % (T[s] * ss(d, s) / 1000 - r)
        print(linha)
    a, e = wsum(d)
    print('ponderado %.2f%% real %.2f esperado %.2f gap %.2f' % (a / e * 100, a, e, e - a))
    if 'us' in H[d]:
        ue = sum(T[s] * H[d]['us'][s] / 1000 for s in srcs)
        print('ponderado (unicas) %.2f%%' % (a / ue * 100))
    if 'site' in H[d]:
        st = H[d]['site']
        print('site %.2f (%+.1f%% vs %.2f) eCPM %.2f | seis sources %.2f = %.2f%% do site | sms %.2f' % (
            st[0], (st[0] / H[p]['site'][0] - 1) * 100 if 'site' in H[p] else 0, H[p]['site'][0] if 'site' in H[p] else 0,
            st[0] / st[1] * 1000, a, a / st[0] * 100, H[d]['raw']['sms'][0]))
    print('projeto rpms %.2f (%.1f%%)' % (H[d]['projeto_rpms'], H[d]['projeto_rpms'] / PROJ * 100))
    if 'rebid' in H[d]:
        u = H[d]['rebid']
        o = sum(u['ow']['rev']); t = sum(u['tr']['rev'])
        rq = sum(u['ow']['req']) + sum(u['tr']['req'])
        m = H[d]['raw']['meta']
        sm = ss(d, 'meta')
        print('rebid ow %.2f tr %.2f total %.2f = %.1f%% da meta | req %d de %d = %.1f%% | rpms sem rebid %.2f (%.1f%%)' % (
            o, t, o + t, (o + t) / m[0] * 100, rq, m[2], rq / m[2] * 100, (m[0] - o - t) / sm * 1000, (m[0] - o - t) / sm * 1000 / T['meta'] * 100))
        for k, nome in (('ow', 'offerwall rb'), ('tr', 'top_rec rb')):
            ec = [r_ / (1) for r_ in u[k]['rev']]
            print('   %s receita por faixa %s | requisicoes %s' % (nome, u[k]['rev'], u[k]['req']))
        for k, nome in (('ow', 'offerwall'), ('tr', 'top_rec'), ('i', 'interstitial')):
            r_, i_, q_ = u['base'][k]
            print('   %s base rev %.2f eCPM %.2f fill %.1f%%' % (nome, r_, r_ / i_ * 1000, i_ / q_ * 100))

a3 = sum(rev(x, s) for x in dias for s in srcs)
e3 = sum(T[s] * ss(x, s) / 1000 for x in dias for s in srcs)
print('\n== %d dias juntos ==' % len(dias))
print('ponderado %.2f%% real %.2f esperado %.2f gap %.2f' % (a3 / e3 * 100, a3, e3, e3 - a3))
for s in srcs:
    r_ = sum(rev(x, s) for x in dias); s_ = sum(ss(x, s) for x in dias)
    linha = '%-12s rev %.2f rpms %.2f %.1f%% gap %.2f' % (s, r_, r_ / s_ * 1000, r_ / s_ * 1000 / T[s] * 100, T[s] * s_ / 1000 - r_)
    if all('us' in H[x] for x in dias):
        u_ = sum(H[x]['us'][s] for x in dias)
        linha += ' | unicas %.2f (%.1f%%)' % (r_ / u_ * 1000, r_ / u_ * 1000 / T[s] * 100)
    print(linha)
if all('us' in H[x] for x in dias):
    ue3 = sum(T[s] * H[x]['us'][s] / 1000 for x in dias for s in srcs)
    print('ponderado (unicas) %.2f%%' % (a3 / ue3 * 100))

ult7 = ordem[-7:] if dias[-1] == ordem[-1] else ordem[max(0, ordem.index(dias[-1]) - 6):ordem.index(dias[-1]) + 1]
a7 = sum(rev(x, s) for x in ult7 for s in srcs)
e7 = sum(T[s] * ss(x, s) / 1000 for x in ult7 for s in srcs)
print('\n7 dias (%s a %s): %.2f%%' % (ult7[0], ult7[-1], a7 / e7 * 100))
for s in srcs:
    r_ = sum(rev(x, s) for x in ult7); s_ = sum(ss(x, s) for x in ult7)
    print('  7d %-12s rpms %.2f %.1f%%' % (s, r_ / s_ * 1000, r_ / s_ * 1000 / T[s] * 100))
print('\nSeries (% da meta de RPMS):')
for s in srcs:
    print('  ', s, [(x, round(pct(x, s), 1)) for x in ordem])
print('   ponderado', [(x, round(wsum(x)[0] / wsum(x)[1] * 100, 1)) for x in ordem])
print('   projeto', [(x, H[x]['projeto_rpms']) for x in ordem])
print('   eCPM meta', [(x, round(H[x]['raw']['meta'][0] / H[x]['raw']['meta'][1] * 1000, 2)) for x in ordem])
print('   MR meta', [(x, H[x]['raw']['meta'][3]) for x in ordem])
print('\nPara fim de semana x fim de semana anterior, compare os dias de sabado/domingo na mao com esses numeros.')
