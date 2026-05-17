from graph import GraphAdjList
from utilidades import print_resultado_teste


grafo = GraphAdjList(10)

arestas = [
    (0, 1), (0, 2), (1, 3), (2, 3),
    (3, 4), (4, 5), (5, 6), (6, 7),
    (7, 8), (8, 9), (9, 0), (2, 5),
]
for u, v in arestas:
    grafo.add_edge(u, v)

print("Lista de adjacência:")
grafo.imprimir_lista()

print("\nValidação de consistência (cada aresta aparece nos dois sentidos):")
consistente = True
for vertice, vizinhos in grafo.lista_adjacencias.items():
    for vizinho in vizinhos:
        if vertice not in grafo.lista_adjacencias[vizinho]:
            consistente = False
            break
print(f"Todas as arestas refletem nos dois sentidos: ", print_resultado_teste(consistente))

print(f"\nNúmero de vértices: {grafo.num_vertices}")
print(f"Número de arestas: {sum(len(v) for v in grafo.lista_adjacencias.values()) // 2}")
