from collections import deque


def suspender_encaminhamento(grafo, origem, destino):
    if not grafo.tem_vertice(origem):
        print(f"Erro: O setor '{origem}' não existe.")
        return False
    if not grafo.tem_vertice(destino):
        print(f"Erro: O setor '{destino}' não existe.")
        return False
    if not grafo.tem_aresta(origem, destino):
        print(f"Erro: Não existe encaminhamento de '{origem}' para '{destino}'.")
        return False
    grafo.remover_aresta(origem, destino)
    print(f"Encaminhamento de '{origem}' para '{destino}' foi suspenso.")
    return True


def bfs_caminho_minimo(grafo, origem, destino):
    if not grafo.tem_vertice(origem):
        print(f"Erro: O setor de origem '{origem}' não existe.")
        return None
    if not grafo.tem_vertice(destino):
        print(f"Erro: O setor de destino '{destino}' não existe.")
        return None
    if origem == destino:
        print(f"O documento já está em '{destino}'.")
        return [origem]

    fila = deque()
    fila.append((origem, [origem]))
    visitados = set()
    visitados.add(origem)

    while fila:
        setor_atual, caminho_atual = fila.popleft()
        vizinhos = grafo.vizinhos(setor_atual)
        for vizinho in vizinhos:
            if vizinho in visitados:
                continue
            visitados.add(vizinho)
            novo_caminho = caminho_atual + [vizinho]
            if vizinho == destino:
                return novo_caminho
            fila.append((vizinho, novo_caminho))

    print(f"Não há caminho de '{origem}' para '{destino}' com os encaminhamentos disponíveis.")
    return None


def dfs_caminho(grafo, origem, destino):
    if not grafo.tem_vertice(origem):
        print(f"Erro: O setor de origem '{origem}' não existe.")
        return None
    if not grafo.tem_vertice(destino):
        print(f"Erro: O setor de destino '{destino}' não existe.")
        return None
    if origem == destino:
        print(f"O documento já está em '{destino}'.")
        return [origem]

    visitados = set()

    def dfs_recursiva(setor_atual, caminho_atual):
        visitados.add(setor_atual)
        if setor_atual == destino:
            return caminho_atual
        vizinhos = grafo.vizinhos(setor_atual)
        for vizinho in vizinhos:
            if vizinho in visitados:
                continue
            resultado = dfs_recursiva(vizinho, caminho_atual + [vizinho])
            if resultado is not None:
                return resultado
        return None

    caminho = dfs_recursiva(origem, [origem])
    if caminho is None:
        print(f"Não há caminho de '{origem}' para '{destino}' com os encaminhamentos disponíveis.")
    return caminho


def exibir_caminho(caminho):
    if caminho is None or len(caminho) == 0:
        print("Nenhum caminho disponível.")
        return
    if len(caminho) == 1:
        print(f"Documento já está no destino: {caminho[0]}")
        return
    num_repasses = len(caminho) - 1
    print(f"\nCaminho encontrado com {num_repasses} repasse(s):")
    print(" -> ".join(caminho))

# teste se esta funcionando como planejado
if __name__ == "__main__":
    from dados import criar_grafo_inicial

    print("=== TESTE DO MÓDULO REGRAS.PY ===\n")

    rede = criar_grafo_inicial()

    print("1. Buscar caminho de PROTOCOLO para ARQUIVO:")
    caminho = bfs_caminho_minimo(rede, "PROTOCOLO", "ARQUIVO")
    exibir_caminho(caminho)

    print("\n" + "="*50 + "\n")

    print("2. Buscar caminho de TI para TI:")
    caminho = bfs_caminho_minimo(rede, "TI", "TI")
    exibir_caminho(caminho)

    print("\n" + "="*50 + "\n")

    print("3. Buscar caminho de ALMOXARIFADO para ARQUIVO:")
    caminho = bfs_caminho_minimo(rede, "ALMOXARIFADO", "ARQUIVO")

    print("\n" + "="*50 + "\n")

    print("4. Suspender SECRETARIA -> DIRETORIA e buscar caminho novamente:")
    suspender_encaminhamento(rede, "SECRETARIA", "DIRETORIA")
    print("\nBuscando caminho de SECRETARIA para DIRETORIA:")
    caminho = bfs_caminho_minimo(rede, "SECRETARIA", "DIRETORIA")
    exibir_caminho(caminho)

    print("\n" + "="*50 + "\n")

    print("5. Buscar caminho de ARQUIVO para PROTOCOLO (impossível):")
    caminho = bfs_caminho_minimo(rede, "ARQUIVO", "PROTOCOLO")

    print("\n" + "="*50 + "\n")

    print("6. Comparar BFS e DFS de PROTOCOLO para AUDITORIA:")
    print("\nUsando BFS:")
    caminho_bfs = bfs_caminho_minimo(rede, "PROTOCOLO", "AUDITORIA")
    exibir_caminho(caminho_bfs)

    print("\nUsando DFS:")
    caminho_dfs = dfs_caminho(rede, "PROTOCOLO", "AUDITORIA")
    exibir_caminho(caminho_dfs)

    print("\n" + "="*50 + "\n")

    print("7. Tentar suspender encaminhamento que não existe:")
    suspender_encaminhamento(rede, "ARQUIVO", "PROTOCOLO")
