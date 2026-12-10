from dados import criar_grafo_inicial
from grafo import consultar_vizinhos
from buscas import dfs_alcancaveis, bfs_caminho_minimo
from regras import suspender_encaminhamento


def ler_setor(mensagem):
    return input(mensagem).strip().upper()


def exibir_menu():
    print("\n" + "=" * 55)
    print("  SISTEMA DE TRAMITAÇÃO DE DOCUMENTOS - TEMA 3")
    print("=" * 55)
    print("1 - Listar setores cadastrados e rede atual")
    print("2 - Consultar encaminhamentos disponíveis de um setor")
    print("3 - Verificar setores alcançáveis (DFS)")
    print("4 - Calcular caminho mínimo entre setores (BFS)")
    print("5 - Suspender encaminhamento entre setores")
    print("6 - Restaurar rede inicial de dados")
    print("0 - Sair")
    print("=" * 55)


def listar_rede(grafo):
    print("\n--- Setores e Encaminhamentos Ativos ---")
    for setor in grafo.vertices():
        destinos = grafo.vizinhos(setor)
        if destinos:
            print(f"  {setor:<12} -> {', '.join(destinos)}")
        else:
            print(f"  {setor:<12} -> (sem saídas)")


def executar_dfs(grafo):
    origem = ler_setor("Informe o setor de origem: ")
    try:
        alcancaveis = dfs_alcancaveis(grafo, origem)
        if not alcancaveis:
            print(f"A partir de '{origem}', nenhum outro setor pode ser alcançado.")
        else:
            print(f"Setores alcançáveis a partir de '{origem}' ({len(alcancaveis)}):")
            print(" -> ".join(alcancaveis))
    except ValueError as erro:
        print(f"Erro: {erro}")


def executar_bfs(grafo):
    origem = ler_setor("Informe o setor de origem: ")
    destino = ler_setor("Informe o setor de destino: ")

    try:
        resultado = bfs_caminho_minimo(grafo, origem, destino)
        if resultado is None:
            print(
                f"Não há caminho disponível de '{origem}' para '{destino}' "
                "com os encaminhamentos atuais."
            )
        else:
            caminho, arestas = resultado
            if arestas == 0:
                print(f"O documento já se encontra no setor de destino ('{destino}').")
            else:
                print(f"\nCaminho mínimo encontrado ({arestas} repasse(s)):")
                print(" -> ".join(caminho))
    except ValueError as erro:
        print(f"Erro: {erro}")


def executar_suspensao(grafo):
    origem = ler_setor("Informe o setor de origem do encaminhamento: ")
    destino = ler_setor("Informe o setor de destino do encaminhamento: ")
    suspender_encaminhamento(grafo, origem, destino)


def main():
    rede = criar_grafo_inicial()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            listar_rede(rede)

        elif opcao == "2":
            setor = ler_setor("Informe o nome do setor: ")
            consultar_vizinhos(rede, setor)

        elif opcao == "3":
            executar_dfs(rede)

        elif opcao == "4":
            executar_bfs(rede)

        elif opcao == "5":
            executar_suspensao(rede)

        elif opcao == "6":
            rede = criar_grafo_inicial()
            print("Rede restaurada para a configuração inicial com sucesso.")

        elif opcao == "0":
            print("Encerrando o sistema. Até logo!")
            break

        else:
            print("Opção inválida. Digite um número entre 0 e 6.")


if __name__ == "__main__":
    main()
