"""Os quatro jeitos de contar as recorrentes, e a OEIS."""

from areia import juiz
from areia.medidas import quatro_jeitos
from areia.nucleo import Grade


def test_arvores_da_grade_livre_de_cabeca():
    # o quadrado (4 vertices) tem 4 arvores; o caminho de 3 vertices tem 1
    assert juiz.arvores_da_grade_livre(2, 2) == 4
    assert juiz.arvores_da_grade_livre(1, 3) == 1


def test_tomba_do_juiz_bate_com_o_do_nucleo():
    g = Grade(3, 4)
    c = [5, 0, 7, 2, 9, 1, 4, 4, 0, 6, 3, 8]
    assert juiz._tomba(c, 3, 4) == g.estabiliza(c)[0]


def test_quatro_jeitos_nas_grades_pequenas():
    for n, m in ((1, 1), (1, 2), (1, 3), (2, 2), (1, 5), (2, 3)):
        a, b, c, d = quatro_jeitos(n, m)
        assert a == b == c == d


def test_2_x_4():
    assert quatro_jeitos(2, 4) == (30305, 30305, 30305, 30305)


def test_dualidade_ate_8_x_8():
    for n in range(1, 9):
        for m in range(n, 9):
            assert Grade(n, m).ordem_do_grupo() == juiz.arvores_da_grade_livre(n + 1, m + 1)


def test_a_oeis():
    for n in range(1, 8):
        assert Grade(n, n).ordem_do_grupo() == juiz.A007341[n]
