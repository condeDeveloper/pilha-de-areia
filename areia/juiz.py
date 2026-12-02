"""Os juizes: arvores do dual por fracoes, e as recorrentes por alcance.

1. Dualidade planar. A grade n x m com a borda ligada num sorvedouro e o dual
   da grade LIVRE de (n+1) x (m+1) vertices, e grafos duais planares tem o
   mesmo numero de arvores geradoras. Conta as arvores da grade livre pelo
   teorema de Kirchhoff, com eliminacao gaussiana em Fraction (sem Bareiss, sem
   o laplaciano do nucleo).

2. Alcance. As recorrentes sao exatamente as estaveis que se alcancam a partir
   da maxima (3 em toda casa) jogando graos. O juiz faz uma busca em largura a
   partir da maxima, com um tombamento proprio (varredura linha por linha, sem
   pilha), e conta quantas aparecem. Nao usa o teste da queima.

3. A OEIS. A007341 (arvores geradoras da grade n x n) e, pela dualidade, a
   ordem do grupo de areia da grade (n-1) x (n-1). Lista copiada por programa
   do b-file.
"""

from collections import deque
from fractions import Fraction

# A007341: arvores geradoras da grade de n x n vertices, n = 1..8
A007341 = [1, 4, 192, 100352, 557568000, 32565539635200, 19872369301840986112, 126231322912498539682594816]


def arvores_da_grade_livre(n, m):
    """Arvores geradoras da grade de n x m vertices (sem sorvedouro)."""
    N = n * m
    if N == 1:
        return 1
    L = [[Fraction(0)] * N for _ in range(N)]
    for i in range(n):
        for j in range(m):
            k = i * m + j
            for di, dj in ((1, 0), (0, 1)):
                a, b = i + di, j + dj
                if a < n and b < m:
                    kk = a * m + b
                    L[k][kk] -= 1
                    L[kk][k] -= 1
                    L[k][k] += 1
                    L[kk][kk] += 1
    A = [row[1:] for row in L[1:]]
    t = len(A)
    det = Fraction(1)
    for c in range(t):
        p = next((r for r in range(c, t) if A[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            A[c], A[p] = A[p], A[c]
            det = -det
        det *= A[c][c]
        for r in range(c + 1, t):
            f = A[r][c] / A[c][c]
            if f:
                for k in range(c, t):
                    A[r][k] -= f * A[c][k]
    assert det.denominator == 1
    return int(det)


def _tomba(c, n, m):
    """Estabiliza varrendo a grade linha por linha ate nada mais tombar."""
    c = list(c)
    mudou = True
    while mudou:
        mudou = False
        for i in range(n):
            for j in range(m):
                k = i * m + j
                if c[k] >= 4:
                    q = c[k] // 4
                    c[k] -= 4 * q
                    mudou = True
                    if i > 0:
                        c[k - m] += q
                    if i < n - 1:
                        c[k + m] += q
                    if j > 0:
                        c[k - 1] += q
                    if j < m - 1:
                        c[k + 1] += q
    return tuple(c)


def recorrentes_por_alcance(n, m):
    """Quantas estaveis se alcancam da maxima jogando um grao por vez."""
    inicio = (3,) * (n * m)
    vistos = {inicio}
    fila = deque([inicio])
    while fila:
        c = fila.popleft()
        for k in range(n * m):
            d = list(c)
            d[k] += 1
            e = _tomba(d, n, m)
            if e not in vistos:
                vistos.add(e)
                fila.append(e)
    return len(vistos)
