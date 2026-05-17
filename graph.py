
class GraphAdjList:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.lista_adjacencias = {i: [] for i in range(num_vertices)}
        
    def add_vertex(self, v):
        if v not in self.lista_adjacencias:
            self.lista_adjacencias[v] = []
            self.num_vertices += 1
        
    def add_edge(self, u, v, directed=False):
        self.lista_adjacencias[u].append(v)
        if not directed:
            self.lista_adjacencias[v].append(u)
        
    def imprimir_lista(self):
        for vertice, adjacentes in self.lista_adjacencias.items():
            print(f"{vertice}: {adjacentes}")


class GraphAdjMatrix:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.index = {i: i for i in range(num_vertices)}
        self.mat = [[0] * num_vertices for _ in range(num_vertices)]

    def add_vertex(self, v):
        if v in self.index:
            return
        self.index[v] = self.num_vertices
        self.num_vertices += 1
        for row in self.mat:
            row.append(0)
        self.mat.append([0] * self.num_vertices)

    def add_edge(self, u, v, directed=False):
        i, j = self.index[u], self.index[v]
        self.mat[i][j] = 1
        if not directed:
            self.mat[j][i] = 1

    def has_edge(self, u, v):
        if u not in self.index or v not in self.index:
            return False
        i, j = self.index[u], self.index[v]
        return self.mat[i][j] == 1

    def imprimir_matriz(self):
        for linha in self.mat:
            print(linha)
