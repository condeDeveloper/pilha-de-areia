"""As medidas do README: os quatro jeitos de contar, a identidade com a cruz, o grupo."""

from collections import Counter
from functools import lru_cache

from . import juiz
from .nucleo import Grade


def quatro_jeitos(n, m, forca_bruta=True):
    """(determinante, arvores do dual, queima em todas as estaveis, alcance da maxima)."""
    g = Grade(n, m)
    det = g.ordem_do_grupo()
    arv = juiz.arvores_da_grade_livre(n + 1, m + 1)
    if not forca_bruta:
        return det, arv, None, None
    return det, arv, g.conta_recorrentes(), juiz.recorrentes_por_alcance(n, m)


@lru_cache(maxsize=None)
def identidade(n):
    return Grade(n, n).identidade()


def sem_a_cruz(c, n):
    """Tira a linha e a coluna do meio de uma configuracao n x n (n impar)."""
    h = n // 2
    return tuple(c[i * n + j] for i in range(n) if i != h for j in range(n) if j != h)


def cruz(k):
    """A linha do meio da identidade de (2k+1) x (2k+1), como texto."""
    n = 2 * k + 1
    c = identidade(n)
    return ''.join(map(str, c[k * n:(k + 1) * n]))


def a_cruz_explica(kmax):
    """Para quais k de 1 a kmax a identidade de 2k+1 e a de 2k com uma cruz no meio."""
    return [k for k in range(1, kmax + 1) if sem_a_cruz(identidade(2 * k + 1), 2 * k + 1) == identidade(2 * k)]


def contagem_da_identidade(n):
    """{graos: casas} da identidade de n x n."""
    return dict(sorted(Counter(identidade(n)).items()))


def a_cruz_e_simetrica(k):
    """A coluna do meio e igual a linha do meio, e a linha e um palindromo."""
    n = 2 * k + 1
    c = identidade(n)
    linha = [c[k * n + j] for j in range(n)]
    coluna = [c[i * n + k] for i in range(n)]
    return linha == coluna and linha == linha[::-1]


@lru_cache(maxsize=None)
def grupo(n, m=None):
    return tuple(Grade(n, m or n).grupo())


def posto(n):
    """Quantos fatores ciclicos (geradores) o grupo do n x n precisa."""
    return len(grupo(n))
