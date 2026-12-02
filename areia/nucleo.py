"""A pilha de areia abeliana numa grade n x m, com a borda caindo num sorvedouro.

Cada casa guarda graos. Uma casa com 4 ou mais TOMBA: perde 4 graos e da um
para cada vizinha; na borda, o grao que sairia da grade cai fora (o
sorvedouro). Uma configuracao e estavel quando toda casa tem de 0 a 3 graos,
e estabilizar e tombar ate parar. A ordem dos tombos nao muda o resultado
(Dhar, 1990): por isso "abeliana".

Recorrentes sao as estaveis que voltam a aparecer quando se joga areia sem
parar. Com a soma "junta casa a casa e estabiliza", elas formam um grupo
abeliano, o grupo de areia, e a ordem dele e o determinante do laplaciano
reduzido (o teorema da arvore de Kirchhoff, lido ao contrario).

Uma configuracao e um tuple de n*m inteiros, linha por linha.
"""


class Grade:
    def __init__(self, n, m):
        self.n, self.m = n, m
        self.tamanho = n * m
        self.vizinhos = []
        self.borda = []
        for i in range(n):
            for j in range(m):
                v = [(i + di) * m + (j + dj) for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1))
                     if 0 <= i + di < n and 0 <= j + dj < m]
                self.vizinhos.append(v)
                self.borda.append(4 - len(v))

    def estabiliza(self, c):
        """(configuracao estavel, numero de tombos)."""
        c = list(c)
        pilha = [k for k in range(self.tamanho) if c[k] >= 4]
        tombos = 0
        viz = self.vizinhos
        while pilha:
            k = pilha.pop()
            if c[k] < 4:
                continue
            q = c[k] // 4
            c[k] -= 4 * q
            tombos += q
            for v in viz[k]:
                c[v] += q
                if c[v] >= 4:
                    pilha.append(v)
        return tuple(c), tombos

    def soma(self, a, b):
        return self.estabiliza([x + y for x, y in zip(a, b)])[0]

    def maximo(self):
        return (3,) * self.tamanho

    def identidade(self):
        """O neutro do grupo: (6 - (6)estavel)estavel, com 6 em toda casa."""
        seis = [6] * self.tamanho
        a, _ = self.estabiliza(seis)
        return self.estabiliza([6 - x for x in a])[0]

    def recorrente(self, c):
        """Teste da queima de Dhar: soma o que a borda perderia e estabiliza.

        A configuracao e recorrente exatamente quando volta a ela mesma (cada
        casa tomba uma vez, como um fogo que entra pela borda e queima tudo).
        """
        d, _ = self.estabiliza([x + b for x, b in zip(c, self.borda)])
        return d == tuple(c)

    def laplaciano(self):
        """O laplaciano reduzido: 4 na diagonal, -1 entre vizinhas."""
        L = [[0] * self.tamanho for _ in range(self.tamanho)]
        for k in range(self.tamanho):
            L[k][k] = 4
            for v in self.vizinhos[k]:
                L[k][v] = -1
        return L

    def ordem_do_grupo(self):
        return determinante(self.laplaciano())

    def grupo(self):
        """Os fatores invariantes do grupo de areia, sem os 1: Z_d1 x Z_d2 x ..."""
        return [d for d in forma_de_smith(self.laplaciano()) if d != 1]

    def conta_recorrentes(self):
        """Conta as recorrentes entre TODAS as 4^(n m) estaveis. So para grade pequena."""
        from itertools import product
        return sum(1 for c in product(range(4), repeat=self.tamanho) if self.recorrente(c))


def determinante(M):
    """Determinante inteiro por Bareiss: so divisoes exatas, sem fracao."""
    A = [r[:] for r in M]
    n = len(A)
    if n == 0:
        return 1
    sinal = 1
    anterior = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for r in range(k + 1, n):
                if A[r][k]:
                    A[k], A[r] = A[r], A[k]
                    sinal = -sinal
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // anterior
        anterior = A[k][k]
    return sinal * A[n - 1][n - 1]


def forma_de_smith(M):
    """Os fatores invariantes de uma matriz inteira quadrada (forma normal de Smith).

    Pivo = menor entrada nao nula; zera a linha e a coluna dele por divisao
    com resto; se ainda sobrar entrada que o pivo nao divide, soma aquela
    linha na do pivo e repete. Cada fator divide o seguinte.
    """
    A = [r[:] for r in M]
    n = len(A)
    fatores = []
    for k in range(n):
        while True:
            piv = None
            for i in range(k, n):
                for j in range(k, n):
                    if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                        piv = (i, j)
            if piv is None:
                return fatores + [0] * (n - k)
            i, j = piv
            A[k], A[i] = A[i], A[k]
            for r in A:
                r[k], r[j] = r[j], r[k]
            p = A[k][k]
            limpo = True
            for i in range(k + 1, n):
                q = A[i][k] // p
                if q:
                    for j in range(k, n):
                        A[i][j] -= q * A[k][j]
                if A[i][k]:
                    limpo = False
            for j in range(k + 1, n):
                q = A[k][j] // p
                if q:
                    for i in range(k, n):
                        A[i][j] -= q * A[i][k]
                if A[k][j]:
                    limpo = False
            if not limpo:
                continue
            ruim = next((i for i in range(k + 1, n) if any(A[i][j] % p for j in range(k + 1, n))), None)
            if ruim is None:
                break
            for j in range(k, n):
                A[k][j] += A[ruim][j]
        fatores.append(abs(A[k][k]))
    return fatores
