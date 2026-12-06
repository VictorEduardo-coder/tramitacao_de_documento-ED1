class Grafo:
    def __init__(self):
        self._adj = {}

    def tem_vertice(self, vertice):
        return vertice in self._adj

    def adicionar_vertice(self, vertice):
        if vertice is None or self.tem_vertice(vertice):
            return False
        if isinstance(vertice, str) and vertice.strip() == "":
            return False
        self._adj[vertice] = []
        return True

    def tem_aresta(self, origem, destino):
        if not self.tem_vertice(origem) or not self.tem_vertice(destino):
            return False
        return destino in self._adj[origem]

    def adicionar_aresta(self, origem, destino):
        if not self.tem_vertice(origem) or not self.tem_vertice(destino):
            return False
        if origem == destino or destino in self._adj[origem]:
            return False
        self._adj[origem].append(destino)
        return True

    def remover_aresta(self, origem, destino):
        if not self.tem_vertice(origem) or not self.tem_vertice(destino):
            return False
        if destino not in self._adj[origem]:
            return False
        self._adj[origem].remove(destino)
        return True

    def vertices(self):
        return list(self._adj.keys())

    def vizinhos(self, vertice):
        return list(self._adj[vertice])


def consultar_vizinhos(grafo, setor):
    if not grafo.tem_vertice(setor):
        print(f"Setor '{setor}' não encontrado.")
        return None

    destinos = grafo.vizinhos(setor)
    if len(destinos) == 0:
        print(f"O setor '{setor}' não possui encaminhamentos disponíveis no momento.")
    else:
        print(f"Encaminhamentos disponíveis a partir de {setor}: {', '.join(destinos)}")
    return destinos
