from graph import GraphAdjMatrix
from utilidades import print_resultado_teste


grafo = GraphAdjMatrix(10)

arestas = [
    (0, 1), (0, 2), (1, 3), (2, 3),
    (3, 4), (4, 5), (5, 6), (6, 7),
    (7, 8), (8, 9), (9, 0), (2, 5),
]
for u, v in arestas:
    grafo.add_edge(u, v)

print("Matriz de adjacência:")
grafo.imprimir_matriz()

print("\nConsulta de adjacência em arestas existentes:")
for u, v in arestas:
    print(f"método has_edge entre {u} e {v} deve retornar True: ", print_resultado_teste(grafo.has_edge(u, v) is True))
print()
print(f"método has_edge entre 0 e 5 deve retornar False: ", print_resultado_teste(grafo.has_edge(0, 5) is False))
