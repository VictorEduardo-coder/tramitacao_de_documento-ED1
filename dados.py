from grafo import Grafo, consultar_vizinhos

SETORES = [
    "PROTOCOLO",
    "SECRETARIA",
    "JURIDICO",
    "RH",
    "TI",
    "COMPRAS",
    "FINANCEIRO",
    "AUDITORIA",
    "DIRETORIA",
    "ARQUIVO",
]

ENCAMINHAMENTOS = [
    ("PROTOCOLO", "SECRETARIA"),
    ("PROTOCOLO", "RH"),
    ("PROTOCOLO", "TI"),
    ("SECRETARIA", "DIRETORIA"),
    ("SECRETARIA", "JURIDICO"),
    ("SECRETARIA", "COMPRAS"),
    ("JURIDICO", "DIRETORIA"),
    ("JURIDICO", "SECRETARIA"),
    ("RH", "SECRETARIA"),
    ("RH", "FINANCEIRO"),
    ("TI", "COMPRAS"),
    ("TI", "SECRETARIA"),
    ("COMPRAS", "FINANCEIRO"),
    ("COMPRAS", "JURIDICO"),
    ("FINANCEIRO", "AUDITORIA"),
    ("FINANCEIRO", "COMPRAS"),
    ("AUDITORIA", "DIRETORIA"),
    ("AUDITORIA", "ARQUIVO"),
    ("DIRETORIA", "ARQUIVO"),
    ("DIRETORIA", "JURIDICO"),
]


def criar_grafo_inicial():
    grafo = Grafo()

    for setor in SETORES:
        grafo.adicionar_vertice(setor)

    for origem, destino in ENCAMINHAMENTOS:
        grafo.adicionar_aresta(origem, destino)

    return grafo


if __name__ == "__main__":
    rede = criar_grafo_inicial()

    print("Setores cadastrados:", rede.vertices())
    print()

    for setor in rede.vertices():
        print(f"{setor}: {rede.vizinhos(setor)}")

    print()
    consultar_vizinhos(rede, "PROTOCOLO")
    consultar_vizinhos(rede, "ARQUIVO")
    consultar_vizinhos(rede, "ALMOXARIFADO")

    print("\nSuspendendo encaminhamento SECRETARIA -> JURIDICO:")
    rede.remover_aresta("SECRETARIA", "JURIDICO")
    consultar_vizinhos(rede, "SECRETARIA")
    consultar_vizinhos(rede, "JURIDICO")
