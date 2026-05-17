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

mermaid = grafo.to_mermaid()
print("GRAFO:\n")
print(mermaid)

linhas_arestas = [l for l in mermaid.split("\n") if "---" in l]

print(f"\nNúmero de arestas no Mermaid igual ao original: ", print_resultado_teste(len(linhas_arestas) == 12))

todas_presentes = True
for u, v in arestas:
    a, b = sorted((u, v))
    if f"    {a} --- {b}" not in linhas_arestas:
        todas_presentes = False
        break
print(f"Todas as 12 arestas originais estão presentes: ", print_resultado_teste(todas_presentes))
