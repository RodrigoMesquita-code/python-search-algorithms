import heapq
import matplotlib.pyplot as plt
import numpy as np

grid = np.zeros((10,10))

inicio = (0,0)
objetivo = (9,9)

obstaculos = [
    (2,2), (3,2), (4,2),
    (6,6), (6,7), (6,8),
    (7,4), (8,4)
]

for obs in obstaculos:
    grid[obs] = -1


fila = []

heapq.heappush(fila, (0, inicio))

distancia = {}

distancia[inicio] = 0

veio_de = {}

veio_de[inicio] = None

while fila:

    custo_atual, atual = heapq.heappop(fila)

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

            novo_custo = custo_atual + 1

            if (vx,vy) not in distancia or novo_custo < distancia[(vx,vy)]:

                distancia[(vx,vy)] = novo_custo

                heapq.heappush(fila, (novo_custo, (vx,vy)))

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
        color='orange',
        s=150
    )

plt.scatter(inicio[1], 9-inicio[0], color='green', s=300, label='Início')
plt.scatter(objetivo[1], 9-objetivo[0], color='red', s=300, label='Objetivo')

plt.title("Algoritmo de Dijkstra")
plt.grid(True)
plt.legend()

plt.savefig("dijkstra.png")

plt.show()