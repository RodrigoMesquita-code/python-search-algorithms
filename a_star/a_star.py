import heapq
import matplotlib.pyplot as plt
import numpy as np

grid = np.zeros((10,10))

inicio = (0,0)
objetivo = (9,9)

obstaculos = [
    (1,2), (2,2), (3,2),
    (4,5), (5,5), (6,5),
    (7,7), (8,7)
]

for obs in obstaculos:
    grid[obs] = -1


def heuristica(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


fila = []

heapq.heappush(fila, (0, inicio))

veio_de = {}

custo = {}

veio_de[inicio] = None
custo[inicio] = 0

while fila:

    _, atual = heapq.heappop(fila)

    if atual == objetivo:
        break

    x, y = atual

    vizinhos = [
        (x+1,y),
        (x-1,y),
        (x,y+1),
        (x,y-1)
    ]

    for vx, vy in vizinhos:

        if 0 <= vx < 10 and 0 <= vy < 10:

            if grid[vx,vy] == -1:
                continue

            novo_custo = custo[atual] + 1

            if (vx,vy) not in custo or novo_custo < custo[(vx,vy)]:

                custo[(vx,vy)] = novo_custo

                prioridade = novo_custo + heuristica((vx,vy), objetivo)

                heapq.heappush(fila, (prioridade, (vx,vy)))

                veio_de[(vx,vy)] = atual


caminho = []

atual = objetivo

while atual != inicio:
    caminho.append(atual)
    atual = veio_de[atual]

caminho.append(inicio)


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

plt.title("Algoritmo A*")
plt.grid(True)
plt.legend()

plt.savefig("astar.png")

plt.show()