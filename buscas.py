class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class Pilha:
    def __init__(self):
        self.topo = None
        self.quantidade = 0

    def esta_vazia(self):
        return self.topo is None

    def tamanho(self):
        return self.quantidade

    def empilhar(self, valor):
        novo = No(valor)
        novo.proximo = self.topo
        self.topo = novo
        self.quantidade += 1

    def desempilhar(self):
        if self.esta_vazia():
            raise IndexError("pilha vazia")
        removido = self.topo
        self.topo = removido.proximo
        removido.proximo = None
        self.quantidade -= 1
        return removido.valor


class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.quantidade = 0

    def esta_vazia(self):
        return self.inicio is None

    def tamanho(self):
        return self.quantidade

    def enfileirar(self, valor):
        novo = No(valor)
        if self.fim is None:
            self.inicio = novo
        else:
            self.fim.proximo = novo
        self.fim = novo
        self.quantidade += 1

    def desenfileirar(self):
        if self.esta_vazia():
            raise IndexError("fila vazia")
        removido = self.inicio
        self.inicio = removido.proximo
        if self.inicio is None:
            self.fim = None
        removido.proximo = None
        self.quantidade -= 1
        return removido.valor


def _validar_vertice(grafo, vertice):
    if not grafo.tem_vertice(vertice):
        raise ValueError(f"Setor '{vertice}' não encontrado.")


def dfs_alcancaveis(grafo, origem):
    _validar_vertice(grafo, origem)

    visitados = set()
    alcancaveis = []
    pilha = Pilha()
    pilha.empilhar(origem)

    while not pilha.esta_vazia():
        atual = pilha.desempilhar()

        if atual in visitados:
            continue

        visitados.add(atual)
        if atual != origem:
            alcancaveis.append(atual)

        vizinhos = grafo.vizinhos(atual)
        i = len(vizinhos) - 1
        while i >= 0:
            if vizinhos[i] not in visitados:
                pilha.empilhar(vizinhos[i])
            i -= 1

    return alcancaveis


def bfs_caminho_minimo(grafo, origem, destino):
    _validar_vertice(grafo, origem)
    _validar_vertice(grafo, destino)

    if origem == destino:
        return [origem], 0

    anterior = {origem: None}
    fila = Fila()
    fila.enfileirar(origem)
    encontrou = False

    while not fila.esta_vazia() and not encontrou:
        atual = fila.desenfileirar()

        for vizinho in grafo.vizinhos(atual):
            if vizinho in anterior:
                continue
            anterior[vizinho] = atual
            if vizinho == destino:
                encontrou = True
                break
            fila.enfileirar(vizinho)

    if not encontrou:
        return None

    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]
    caminho.reverse()

    return caminho, len(caminho) - 1


if __name__ == "__main__":
    from dados import criar_grafo_inicial

    rede = criar_grafo_inicial()

    print("DFS a partir de PROTOCOLO:")
    print(dfs_alcancaveis(rede, "PROTOCOLO"))

    print("\nBFS PROTOCOLO -> ARQUIVO:")
    resultado = bfs_caminho_minimo(rede, "PROTOCOLO", "ARQUIVO")
    if resultado is None:
        print("Sem caminho.")
    else:
        caminho, arestas = resultado
        print(" -> ".join(caminho), f"({arestas} arestas)")

    print("\nBFS ARQUIVO -> PROTOCOLO:")
    print(bfs_caminho_minimo(rede, "ARQUIVO", "PROTOCOLO"))

    print("\nSetor inexistente:")
    try:
        dfs_alcancaveis(rede, "ALMOXARIFADO")
    except ValueError as erro:
        print(erro)
