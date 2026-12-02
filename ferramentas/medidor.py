"""Medidor: as tabelas do README em markdown.

    python ferramentas/medidor.py          forca bruta ate 2 x 4, cruz ate k = 12, grupo ate 12 x 12
    python ferramentas/medidor.py --tudo   forca bruta no 3 x 3, cruz ate k = 30, grupo ate 16 x 16
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from areia.medidas import (  # noqa: E402
    a_cruz_e_simetrica,
    a_cruz_explica,
    contagem_da_identidade,
    cruz,
    grupo,
    quatro_jeitos,
)


def main():
    tudo = '--tudo' in sys.argv
    t0 = time.time()

    print('## Recorrentes contadas de quatro jeitos')
    print()
    print('| grade | determinante | arvores do dual | queima em todas as estaveis | alcance da maxima | segundos |')
    print('|---|---|---|---|---|---|')
    grades = [(1, 1), (1, 2), (1, 3), (2, 2), (1, 5), (2, 3), (2, 4)]
    if tudo:
        grades.append((3, 3))
    for n, m in grades:
        t = time.time()
        a, b, c, d = quatro_jeitos(n, m)
        print('| %d x %d | %d | %d | %d | %d | %.1f |' % (n, m, a, b, c, d, time.time() - t))
    for n, m in ((3, 4), (4, 4), (5, 5), (6, 6), (8, 8)):
        a, b, _, _ = quatro_jeitos(n, m, forca_bruta=False)
        print('| %d x %d | %d | %d | - | - | |' % (n, m, a, b))

    print()
    kmax = 30 if tudo else 12
    t = time.time()
    ok = a_cruz_explica(kmax)
    print('## A identidade de (2k+1) x (2k+1) e a de 2k x 2k com uma cruz no meio')
    print()
    print('vale para %d de %d valores de k (1 a %d); cruz simetrica em todos: %s (%.1f s)' % (
        len(ok), kmax, kmax, 'sim' if all(a_cruz_e_simetrica(k) for k in range(1, kmax + 1)) else 'NAO', time.time() - t))
    print()
    print('| k | a linha do meio de (2k+1) x (2k+1) |')
    print('|---|---|')
    for k in range(1, kmax + 1):
        print('| %d | `%s` |' % (k, cruz(k)))

    print()
    print('## Graos da identidade')
    print()
    print('| n | 0 | 1 | 2 | 3 |')
    print('|---|---|---|---|---|')
    for n in range(2, 2 * min(kmax, 12) + 2):
        c = contagem_da_identidade(n)
        print('| %d | %s |' % (n, ' | '.join(str(c.get(g, 0)) for g in range(4))))

    print()
    print('## O grupo de areia do n x n')
    print()
    print('| n | fatores ciclicos | o menor | o maior |')
    print('|---|---|---|---|')
    for n in range(1, (16 if tudo else 12) + 1):
        g = grupo(n)
        print('| %d | %d | %d | %d |' % (n, len(g), g[0], g[-1]))

    print()
    print('medido em %.1f s' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
