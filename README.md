# Python Search Algorithms

Projeto acadêmico desenvolvido em Python com foco em algoritmos clássicos de busca e pathfinding utilizados em Inteligência Artificial.

O projeto contempla implementações visuais dos seguintes algoritmos:

- Busca Heurística
- Algoritmo A*
- Algoritmo de Dijkstra

Todos os algoritmos utilizam grids bidimensionais contendo:
- ponto inicial;
- objetivo;
- obstáculos;
- caminho encontrado.

---

# Objetivo do Projeto

O objetivo deste projeto é demonstrar o funcionamento de algoritmos de busca utilizados em problemas de navegação, otimização e inteligência artificial.

Além da implementação dos algoritmos, o projeto também busca comparar:
- eficiência;
- tomada de decisão;
- utilização de heurística;
- qualidade do caminho encontrado.

---

# Tecnologias Utilizadas

- Python 3
- NumPy
- Matplotlib
- Heapq

---

# Estrutura do Projeto

```bash
python-search-algorithms/
│
├── heuristica/
│   └── busca_heuristica.py
│
├── a_star/
│   └── a_star.py
│
├── dijkstra/
│   └── dijkstra.py
│
├── imagens/
│   ├── heuristica.png
│   ├── astar.png
│   └── dijkstra.png
│
├── relatorio/
│   └── relatorio_busca.docx
│
└── README.md
```

---

# Conceitos Utilizados

## Busca Heurística

A busca heurística utiliza uma função de estimativa para tentar encontrar o objetivo da forma mais rápida possível.

Neste projeto foi utilizada:
- Distância Manhattan

A escolha do próximo movimento é feita com base na menor distância estimada até o objetivo.

### Características
- rápida;
- simples;
- não garante o menor caminho;
- pode ficar presa em caminhos ruins.

---

## Algoritmo A*

O algoritmo A* combina:
- custo real percorrido;
- heurística estimada até o objetivo.

Fórmula utilizada:

```text
f(n) = g(n) + h(n)
```

Onde:
- `g(n)` = custo real do caminho;
- `h(n)` = estimativa heurística.

### Características
- muito eficiente;
- encontra o menor caminho;
- amplamente utilizado em IA e jogos.

---

## Algoritmo de Dijkstra

O algoritmo de Dijkstra encontra o menor caminho entre dois pontos explorando sistematicamente os menores custos possíveis.

Diferente do A*, ele:
- não utiliza heurística;
- explora mais nós;
- garante o menor caminho.

### Características
- extremamente confiável;
- mais lento em grandes espaços;
- utilizado em redes e roteamento.

---

# Funcionamento Geral

Todos os algoritmos seguem a mesma ideia visual:

- verde → ponto inicial;
- vermelho → objetivo;
- preto → obstáculos;
- azul/laranja → caminho encontrado.

Os grids utilizados possuem:
- tamanho 10x10;
- obstáculos posicionados manualmente;
- movimentação em 4 direções.

---

# Resultados

## Busca Heurística

A busca heurística apresentou:
- execução rápida;
- comportamento simples;
- menor precisão em alguns caminhos.

Imagem gerada:

![Busca Heurística](imagens/heuristica.png)

---

## Algoritmo A*

O A* apresentou:
- melhor equilíbrio entre velocidade e precisão;
- caminho otimizado;
- excelente desempenho.

Imagem gerada:

![A*](imagens/astar.png)

---

## Algoritmo de Dijkstra

O algoritmo de Dijkstra apresentou:
- maior exploração do grid;
- alta precisão;
- caminho mínimo garantido.

Imagem gerada:

![Dijkstra](imagens/dijkstra.png)

---

# Comparação dos Algoritmos

| Algoritmo | Usa Heurística | Garante Menor Caminho | Velocidade |
|---|---|---|---|
| Busca Heurística | Sim | Não | Alta |
| A* | Sim | Sim | Alta |
| Dijkstra | Não | Sim | Média |

---

# Aplicações Reais

## Busca Heurística
- sistemas simples de navegação;
- tomada rápida de decisão;
- IA básica.

## A*
- jogos;
- robótica;
- navegação GPS;
- pathfinding.

## Dijkstra
- redes de computadores;
- roteamento;
- logística;
- mapas.

---

# Como Executar

## 1. Instale as bibliotecas

```bash
pip install matplotlib numpy
```

---

## 2. Execute os algoritmos

### Busca Heurística

```bash
python busca_heuristica.py
```

### Algoritmo A*

```bash
python a_star.py
```

### Dijkstra

```bash
python dijkstra.py
```

---

# Autor

Rodrigo Mesquita

Projeto acadêmico desenvolvido para estudos de:
- Inteligência Artificial;
- algoritmos de busca;
- pathfinding;
- aprendizado em Python.