"""Calcula os numeros do weekly do OGC a partir de data/semanas.json.

Uso:  python -I scripts/calc_semanal.py 03/12-09/12

Imprime: site (receita, RPMS, MR, variacao vs semana anterior), conferencia GAM x Mesh, por source
(sessoes, receita, RPMS, eCPM, imp/sessao, req/sessao, MR, % da meta de dezembro, farol, gap, variacoes),
atingimento ponderado (semana e anterior), RPMS por dia por source, RPA/ROAS de Aquisicao e EPC.
Farol do weekly: verde >=100%, amarelo >=90%, vermelho <90% (diferente do relatorio diario, que usa 80%).
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
aqui = os.path.dirname(os.path.abspath(__file__))
H = json.load(open(os.path.join(os.path.dirname(aqui), 'data', 'semanas.json'), encoding='utf-8'))['semanas']
chave = sys.argv[1]
W = H[chave]['semana']
A = H[chave]['anterior']
MD = {'meta': 160, 'rcs': 230, 'pushalert': 50, 'welcomedrip': 105, 'wpp': 90, 'everinbox': 65}   # dezembro/2026
PROJ = 120


def farol(f):
    return 'G' if f >= 1 else 'Y' if f >= .9 else 'R'


S = W['sources']
Pn = A['sources']
site = W['site']
rN = sum(site['rev']); stN = sum(site['starts'])
mrN = sum(a * b for a, b in zip(site['req'], site['mr'])) / sum(site['req'])
rP, stP, mrP = A['site']['rev_total'], A['site']['starts_total'], A['site']['mr']
print('SITE rev %.2f (mesh %.2f) starts %d RPMS %.2f (ant %.2f, %+.1f%%) %.1f%% da meta %d | MR %.2f (ant %.2f) | rev %+.1f%% starts %+.1f%%' % (
    rN, sum(site['mesh_rev']), stN, rN / stN * 1000, rP / stP * 1000, ((rN / stN) / (rP / stP) - 1) * 100,
    rN / stN * 1000 / PROJ * 100, PROJ, mrN, mrP, (rN / rP - 1) * 100, (stN / stP - 1) * 100))
print('RPMS do site por dia', [round(r / s * 1000, 1) for r, s in zip(site['rev'], site['starts'])])
soma = sum(v['rev'] for v in S.values())
print('soma das sources %.2f | resto %.2f' % (soma, rN - soma))
for s, v in W['diario'].items():
    print('  conferencia %-12s diario(Mesh) %.2f  semana(GAM) %.2f' % (s, sum(v['rev']), S[s]['rev']))


def pond(src, meta):
    rec = sum(src[s]['rev'] for s in meta)
    alvo = sum(meta[s] * src[s]['starts'] / 1000 for s in meta)
    return rec / alvo * 100, rec, alvo


print('PONDERADO semana %.1f%% (real %.2f / alvo %.2f) | anterior (metas dez) %.1f%% (real %.2f / alvo %.2f)' % (pond(S, MD) + pond(Pn, MD)))
print()
for s, v in S.items():
    r = v['rev'] / v['starts'] * 1000
    linha = '%-12s st %6d rev %9.2f (%4.1f%% do site) RPMS %7.2f eCPM %6.2f imp/st %4.2f req/st %5.2f MR %.2f' % (
        s, v['starts'], v['rev'], v['rev'] / rN * 100, r, v['rev'] / v['imp'] * 1000, v['imp'] / v['starts'], v['req'] / v['starts'], v['mr'])
    if s in MD:
        f = r / MD[s]
        linha += ' | meta %d: %.1f%% %s gap %.2f' % (MD[s], f * 100, farol(f), MD[s] * v['starts'] / 1000 - v['rev'])
    b = Pn[s]
    rp = b['rev'] / b['starts'] * 1000
    linha += ' | vs ant: RPMS %+.1f%% st x%.2f rev x%.2f eCPM %+.1f%% imp/st %+.1f%%' % (
        (r / rp - 1) * 100, v['starts'] / b['starts'], v['rev'] / b['rev'],
        ((v['rev'] / v['imp']) / (b['rev'] / b['imp']) - 1) * 100,
        (v['imp'] / v['starts']) / (b['imp'] / b['starts']) * 100 - 100)
    print(linha)
print()
for s, v in W['diario'].items():
    print('RPMS por dia', s, [round(a / b * 1000, 1) for a, b in zip(v['rev'], v['starts'])])
aq = W['aquisicao']
rev, conv, cost = sum(aq['rev']), sum(aq['conv']), sum(aq['cost'])
print('\nRPA %.4f (ant %.4f) | ROAS %.1f%% (ant %.1f%%) | custo %.2f (%.2f/dia; ant %.2f/dia) | RPA por dia %s | ROAS por dia %s' % (
    rev / conv, A['aquisicao']['rpa'], rev / cost * 100, A['aquisicao']['roas_pct'], cost, cost / len(aq['rev']), A['aquisicao']['custo_dia'],
    [round(a / b, 4) for a, b in zip(aq['rev'], aq['conv'])], [round(a / b * 100, 1) for a, b in zip(aq['rev'], aq['cost'])]))
print('\nEPC (razao das somas):')
for s, e in W['epc'].items():
    v = e['rev'] / e['cliques']
    ant = A['epc'].get(s)
    print('  %-12s %.4f (ant %s) meta %s %s %s' % (s, v, ant, e['meta'], ('%.0f%%' % (v / e['meta'] * 100)) if e['meta'] else '', e.get('nota', '')))
