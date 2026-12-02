# pilha-de-areia

A pilha de areia abeliana em Python 3.10+, sem dependência nenhuma: as configurações
recorrentes contadas de quatro jeitos que não se falam, a identidade do grupo de areia até
61 x 61, e a estrutura do grupo do n x n até 16 x 16.

## O que é

Cada casa de uma grade guarda grãos. Uma casa com 4 ou mais **tomba**: perde 4 grãos e dá
um para cada vizinha. Na borda, o grão que sairia da grade cai fora, num sorvedouro. Uma
configuração é estável quando toda casa tem de 0 a 3 grãos. A ordem dos tombos não muda o
resultado final (Dhar, 1990), e é daí que vem o "abeliana".

As **recorrentes** são as estáveis que voltam a aparecer quando se joga areia sem parar. Com
a soma "junta casa a casa e estabiliza", elas formam um grupo, e esse grupo tem um elemento
**identidade**: a configuração que, somada a qualquer recorrente, devolve a mesma.

```
identidade do 5 x 5      do 4 x 4
     23232                 2332
     32123                 3223
     21012                 3223
     32123                 2332
     23232
```

## Os quatro achados

- **Quatro jeitos de contar as recorrentes dão o mesmo número.** São o determinante do
  laplaciano reduzido, as árvores geradoras da grade dual (n+1) x (m+1) pelo teorema de
  Kirchhoff em frações, o teste da queima de Dhar em todas as `4^(nm)` estáveis, e uma
  busca em largura que joga grãos a partir da configuração máxima. No 3 x 3 os quatro dão
  **100.352**. Até 8 x 8, o determinante e as árvores do dual concordam em todas as 36
  grades, e o n x n bate com A007341 até 7 x 7.
- **A identidade de (2k+1) x (2k+1) é a de 2k x 2k com uma cruz enfiada no meio.** Tirando
  a linha e a coluna do meio da identidade ímpar, sobra exatamente a identidade par, para
  todo k de 1 a 30, ou seja, até 61 x 61. A cruz é simétrica, tem 0 no centro, depois uns,
  depois dois, e nunca um 3.
- **Por isso 2k e 2k+1 têm o mesmo número de casas com 3.** O 12 x 12 e o 13 x 13 têm 64
  cada um, o 24 x 24 e o 25 x 25 têm 288. A cruz só acrescenta zeros, uns e dois, e a
  contagem de zeros sobe exatamente um, o do centro.
- **O grupo do n x n precisa de exatamente n geradores.** A forma normal de Smith do
  laplaciano dá `n` fatores cíclicos diferentes de 1, para todo n de 1 a 16. O menor fator
  alterna: 4 nos ímpares e 8 nos pares. O 5 x 5, por exemplo, é
  `Z_4 x Z_16 x Z_48 x Z_102960 x Z_102960`.

## As recorrentes, de quatro jeitos

| grade | determinante | árvores do dual | queima em todas as estáveis | alcance da máxima |
|---|---|---|---|---|
| 1 x 1 | 4 | 4 | 4 | 4 |
| 1 x 2 | 15 | 15 | 15 | 15 |
| 1 x 3 | 56 | 56 | 56 | 56 |
| 2 x 2 | 192 | 192 | 192 | 192 |
| 1 x 5 | 780 | 780 | 780 | 780 |
| 2 x 3 | 2.415 | 2.415 | 2.415 | 2.415 |
| 2 x 4 | 30.305 | 30.305 | 30.305 | 30.305 |
| 3 x 3 | 100.352 | 100.352 | 100.352 | 100.352 |
| 4 x 4 | 557.568.000 | 557.568.000 | - | - |
| 6 x 6 | 19.872.369.301.840.986.112 | igual | - | - |

A força bruta para no 3 x 3: o 3 x 4 já teria 16.777.216 estáveis para queimar.

**Por que a grade dual.** A grade n x m com a borda ligada num sorvedouro é um grafo planar
cujo dual é a grade livre de (n+1) x (m+1) vértices, e grafos duais planares têm o mesmo
número de árvores geradoras. Por isso o 2 x 2 com sorvedouro tem 192, e A007341, que conta as
árvores da grade 3 x 3, também diz 192.

## A cruz

| k | a linha do meio da identidade de (2k+1) x (2k+1) |
|---|---|
| 1 | `101` |
| 2 | `21012` |
| 3 | `2110112` |
| 4 | `221101122` |
| 5 | `21211011212` |
| 6 | `2221110111222` |
| 10 | `222212111101111212222` |
| 15 | `2222222211111110111111122222222` |
| 20 | `22222222222111111111011111111122222222222` |
| 30 | `2212222222222222211111111111110111111111111122222222222222122` |

A coluna do meio é igual à linha do meio em todos os 30 casos.

## Grãos da identidade

| n | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 4 | 0 | 0 | 8 | 8 |
| 5 | 1 | 4 | 12 | 8 |
| 12 | 12 | 8 | 60 | 64 |
| 13 | 13 | 20 | 72 | 64 |
| 20 | 52 | 0 | 156 | 192 |
| 21 | 53 | 20 | 176 | 192 |
| 24 | 52 | 32 | 204 | 288 |
| 25 | 53 | 56 | 228 | 288 |

Até 25 x 25, só três identidades não têm nenhuma casa com 1: a do 2 x 2, a do 4 x 4 e a do
20 x 20.

## O grupo do n x n

| n | fatores cíclicos | o menor | o maior |
|---|---|---|---|
| 1 | 1 | 4 | 4 |
| 2 | 2 | 8 | 24 |
| 3 | 3 | 4 | 224 |
| 4 | 4 | 8 | 6.600 |
| 5 | 5 | 4 | 102.960 |
| 6 | 6 | 8 | 907.816 |
| 7 | 7 | 4 | 2.742.986.176 |
| 8 | 8 | 8 | 14.912.840.232 |

Até 16 x 16 o padrão continua, e o produto dos fatores é sempre o determinante.

## O que as medidas me corrigiram

- **Escrevi neste README que o 20 x 20 era a única identidade sem casa com 1.** Conferindo
  por programa, o 2 x 2 e o 4 x 4 também não têm nenhuma. A frase agora diz os três, e o
  teste prende a lista.

Os quatro jeitos de contar concordaram na primeira rodada. A identidade e a cruz vieram de
olhar a tabela de grãos: as colunas de 3 se repetiam de dois em dois, e a regra da cruz foi o
teste que explicou a repetição. A bateria também tem casos de cabeça,
como um tombo no meio do 3 x 3 e a identidade do 3 x 3, para não depender de juízes que
nunca discordaram.

## Rodar

```bash
pip install -e ".[dev]"
pytest                          # a bateria rápida
pytest -m pesado                # o 3 x 3 por força bruta, a cruz até k = 30, o grupo até 16
python -m areia                 # as identidades de 2 x 2 a 9 x 9
python -m areia 5 7             # uma grade qualquer
python ferramentas/medidor.py --tudo
```

## Mapa

| arquivo | o que faz |
|---|---|
| `areia/nucleo.py` | tombamento por pilha, identidade, queima, determinante de Bareiss, forma de Smith |
| `areia/juiz.py` | árvores do dual em frações, alcance da máxima com tombamento próprio, A007341 |
| `areia/medidas.py` | os quatro jeitos, a cruz, os grãos, o grupo |
| `ferramentas/medidor.py` | imprime as tabelas deste README |
| `testes/test_medidas.py` | os números acima, presos |
| `testes/test_pesados.py` | o 3 x 3, a cruz até 61 x 61, o grupo até 16 x 16 |

29 testes. MIT.
