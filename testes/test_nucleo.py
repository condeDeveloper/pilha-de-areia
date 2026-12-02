"""Tombamento, soma, identidade, queima, determinante e Smith em casos de cabeca."""

from areia.nucleo import Grade, determinante, forma_de_smith


def test_um_tombo_no_meio():
    g = Grade(3, 3)
    c, t = g.estabiliza([0, 0, 0, 0, 4, 0, 0, 0, 0])
    assert c == (0, 1, 0, 1, 0, 1, 0, 1, 0) and t == 1


def test_na_borda_o_grao_cai_fora():
    g = Grade(1, 1)
    assert g.estabiliza([7]) == ((3,), 1)


def test_ordem_dos_tombos_nao_importa():
    g = Grade(3, 4)
    c = [5, 0, 7, 2, 9, 1, 4, 4, 0, 6, 3, 8]
    a, ta = g.estabiliza(c)
    # tombar a mao numa ordem fixa, uma casa de cada vez
    d = list(c)
    tb = 0
    while any(x >= 4 for x in d):
        k = max(range(12), key=lambda i: (d[i] >= 4, -i))
        d[k] -= 4
        tb += 1
        for v in g.vizinhos[k]:
            d[v] += 1
    assert tuple(d) == a and tb == ta


def test_identidade_e_neutra():
    g = Grade(3, 3)
    e = g.identidade()
    assert e == (2, 1, 2, 1, 0, 1, 2, 1, 2)
    for c in [(3,) * 9, (2, 3, 3, 3, 2, 3, 3, 3, 2)]:
        assert g.soma(c, e) == c


def test_maxima_e_recorrente_e_vazia_nao():
    g = Grade(2, 2)
    assert g.recorrente(g.maximo())
    assert not g.recorrente((0, 0, 0, 0))


def test_determinante():
    assert determinante([[2, 1], [1, 2]]) == 3
    assert determinante([[0, 1], [1, 0]]) == -1
    assert determinante([[1, 2], [2, 4]]) == 0


def test_smith_de_cabeca():
    assert forma_de_smith([[2, 0], [0, 3]]) == [1, 6]
    assert forma_de_smith([[2, 0], [0, 4]]) == [2, 4]
    assert forma_de_smith([[4, -1], [-1, 4]]) == [1, 15]


def test_o_produto_dos_fatores_e_o_determinante():
    for n, m in ((2, 2), (3, 3), (2, 5), (4, 4), (3, 6)):
        g = Grade(n, m)
        p = 1
        for d in forma_de_smith(g.laplaciano()):
            p *= d
        assert p == g.ordem_do_grupo()


def test_cada_fator_divide_o_seguinte():
    f = Grade(6, 6).grupo()
    assert all(b % a == 0 for a, b in zip(f, f[1:]))


def test_grupo_do_2_x_2():
    assert Grade(2, 2).grupo() == [8, 24]
