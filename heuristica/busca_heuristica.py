import matplotlib.pyplot as plt
import numpy as np

grid = np.zeros((10, 10))

inicio = (0, 0)
objetivo = (8, 8)

obstaculos = [
    (1,2), (2,2), (3,2),
    (5,5), (5,6), (5,7),
    (7,3), (8,3)
]

for obs in obstaculos:
    grid[obs] = -1

def heuristica(posicao, objetivo):
    return abs(posicao[0] - objetivo[0]) + abs(posicao[1] - objetivo[1])


atual = inicio
caminho = [atual]

while atual != objetivo:

    x, y = atual

    vizinhos = [
        (x+1, y),
        (x-1, y),
        (x, y+1),
        (x, y-1)
    ]

    vizinhos_validos = []

    for vx, vy in vizinhos:

        if 0 <= vx < 10 and 0 <= vy < 10:
            if grid[vx, vy] != -1:
                vizinhos_validos.append((vx, vy))

    atual = min(
        vizinhos_validos,
        key=lambda pos: heuristica(pos, objetivo)
    )

    if atual not in caminho:
        caminho.append(atual)
    else:
        break


plt.figure(figsize=(8,8))

for x in range(10):
    for y in range(10):

        if grid[x,y] == -1:
            plt.scatter(y, 9-x, color='black', s=300)

for passo in caminho:
    plt.scatter(
        passo[1],
        9-passo[0],
        color='blue',
        s=150
    )

plt.scatter(inicio[1], 9-inicio[0], color='green', s=300, label='Início')
plt.scatter(objetivo[1], 9-objetivo[0], color='red', s=300, label='Objetivo')

plt.title("Busca Heurística")
plt.grid(True)
plt.legend()

plt.savefig("heuristica.png")

plt.show()