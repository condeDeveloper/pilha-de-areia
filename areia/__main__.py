"""Linha de comando.

    python -m areia                 a identidade de 2 x 2 a 9 x 9 e o grupo de cada uma
    python -m areia 5 7             a grade 5 x 7: ordem do grupo, fatores e identidade
"""

import sys

from .nucleo import Grade


def mostra(n, m):
    g = Grade(n, m)
    print('grade %d x %d: %d recorrentes, grupo %s' % (
        n, m, g.ordem_do_grupo(), ' x '.join('Z_%d' % d for d in g.grupo())))
    e = g.identidade()
    for i in range(n):
        print('   ' + ''.join(map(str, e[i * m:(i + 1) * m])))


def main():
    args = sys.argv[1:]
    if len(args) == 2:
        mostra(int(args[0]), int(args[1]))
    else:
        for n in range(2, 10):
            mostra(n, n)
            print()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
