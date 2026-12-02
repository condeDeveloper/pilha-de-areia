"""Os numeros do README, presos. Todos sairam do medidor antes de entrar aqui."""

from areia.medidas import a_cruz_e_simetrica, a_cruz_explica, contagem_da_identidade, cruz, grupo, posto


def test_a_cruz_explica_ate_k_12():
    assert a_cruz_explica(12) == list(range(1, 13))


def test_a_cruz_e_simetrica():
    assert all(a_cruz_e_simetrica(k) for k in range(1, 13))


def test_algumas_cruzes():
    assert cruz(1) == '101'
    assert cruz(2) == '21012'
    assert cruz(10) == '222212111101111212222'


def test_o_centro_da_cruz_e_o_unico_zero():
    assert all(cruz(k)[k] == '0' and cruz(k).count('0') == 1 for k in range(1, 13))


def test_a_cruz_nao_tem_3():
    # por isso n = 2k e n = 2k + 1 tem o mesmo numero de casas com 3
    assert all('3' not in cruz(k) for k in range(1, 13))
    for k in range(1, 13):
        assert contagem_da_identidade(2 * k).get(3, 0) == contagem_da_identidade(2 * k + 1).get(3, 0)


def test_graos_da_identidade():
    assert contagem_da_identidade(5) == {0: 1, 1: 4, 2: 12, 3: 8}
    assert contagem_da_identidade(20) == {0: 52, 2: 156, 3: 192}


def test_o_grupo_do_n_x_n_tem_n_geradores():
    assert [posto(n) for n in range(1, 13)] == list(range(1, 13))


def test_o_menor_fator_alterna_4_e_8():
    assert [grupo(n)[0] for n in range(1, 13)] == [4, 8] * 6


def test_fatores_do_5_x_5():
    assert grupo(5) == (4, 16, 48, 102960, 102960)


def test_identidades_sem_nenhuma_casa_com_1():
    assert [n for n in range(2, 26) if contagem_da_identidade(n).get(1, 0) == 0] == [2, 4, 20]
