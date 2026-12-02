"""O 3 x 3 por forca bruta, a cruz ate k = 30 e o grupo ate 16 x 16.

Rodados uma vez no job das tabelas:

    pytest -m pesado
"""

import pytest

from areia.medidas import a_cruz_e_simetrica, a_cruz_explica, grupo, quatro_jeitos

pytestmark = pytest.mark.pesado


def test_3_x_3_de_quatro_jeitos():
    assert quatro_jeitos(3, 3) == (100352, 100352, 100352, 100352)


def test_a_cruz_ate_k_30():
    assert a_cruz_explica(30) == list(range(1, 31))
    assert all(a_cruz_e_simetrica(k) for k in range(1, 31))


def test_n_geradores_ate_16():
    assert [len(grupo(n)) for n in range(1, 17)] == list(range(1, 17))
    assert [grupo(n)[0] for n in range(1, 17)] == [4, 8] * 8
