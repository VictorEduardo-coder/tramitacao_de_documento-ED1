# Projeto final de Estruturas de Dados I - Tema 3 (Parte do Integrante 1)

Este repositório contém a base do projeto para o **Tema 3 (Tramitação de documentos)**, correspondente aos requisitos 1 e 2 do trabalho: a implementação do TAD Grafo com lista de adjacência e o conjunto inicial de dados fictícios.

No contexto do tema, cada vértice representa um setor de uma instituição e cada aresta direcionada de `A` para `B` indica que o setor `A` tem permissão para encaminhar documentos diretamente para o setor `B`.

---

## Estrutura dos arquivos

### 1. `grafo.py`

Reúne a classe `Grafo` e a função de consulta de vizinhos. Como o envio de um documento de um setor para outro depende do sentido permitido, o grafo foi implementado como **direcionado** e sem pesos.

#### Classe `Grafo`

* **`__init__(self)`**
  Cria o dicionário interno `self._adj`, que armazena a lista de adjacência. Cada chave do dicionário é o nome de um setor cadastrado e o valor associado é uma lista com os setores que podem receber documentos dele.

* **`tem_vertice(self, vertice)`**
  Verifica se um setor já está cadastrado no dicionário `self._adj`, retornando `True` ou `False`.

* **`adicionar_vertice(self, vertice)`**
  Cadastra um novo setor no grafo com uma lista de saídas inicialmente vazia. Antes de inserir, confere se o valor não é nulo, vazio ou repetido. Se não puder cadastrar, retorna `False` sem alterar o grafo.

* **`tem_aresta(self, origem, destino)`**
  Confere se os dois setores existem e se já há um encaminhamento ativo saindo de `origem` para `destino`.

* **`adicionar_aresta(self, origem, destino)`**
  Registra a permissão de encaminhamento de `origem` para `destino`. O método impede ligações envolvendo setores inexistentes, laços de um setor para ele mesmo (`origem == destino`) e arestas duplicadas. Como o grafo é direcionado, o destino entra apenas na lista de `origem`.

* **`remover_aresta(self, origem, destino)`**
  Remove `destino` da lista de adjacência de `origem`. Na prática, essa operação aplica a regra do Tema 3 de suspender um encaminhamento em um único sentido: se existir o caminho inverso (`destino` para `origem`), ele continua funcionando normalmente.

* **`vertices(self)`**
  Devolve uma lista com todos os setores cadastrados no grafo. É útil para listagens no menu e conferência dos dados carregados.

* **`vizinhos(self, vertice)`**
  Devolve uma cópia (`list(...)`) da lista de setores para os quais `vertice` pode encaminhar documentos na configuração atual. Retornar uma cópia evita que alterações externas modifiquem acidentalmente `self._adj`, além de manter o formato esperado pelas buscas em profundidade (DFS) e em largura (BFS).

#### Função `consultar_vizinhos(grafo, setor)`

Atende diretamente ao requisito 2 do projeto:
1. Primeiro verifica com `tem_vertice` se o setor informado existe. Caso não exista, avisa no terminal e retorna `None`.
2. Se existir, busca os vizinhos de saída atuais. Quando a lista está vazia, informa que o setor não possui encaminhamentos disponíveis no momento; caso contrário, imprime os destinos separados por vírgula e retorna a lista encontrada.

---

### 2. `dados.py`

Define os dados fictícios iniciais e entrega o grafo pronto para ser usado pelo restante do programa assim que ele inicia.

* **`SETORES`**
  Lista com **10 setores** administrativos (dentro da faixa pedida de 8 a 12 vértices): `PROTOCOLO`, `SECRETARIA`, `JURIDICO`, `RH`, `TI`, `COMPRAS`, `FINANCEIRO`, `AUDITORIA`, `DIRETORIA` e `ARQUIVO`. Os nomes foram mantidos sem acentos para facilitar a digitação no menu do terminal.

* **`ENCAMINHAMENTOS`**
  Lista de pares `(origem, destino)` com as **20 ligações iniciais**. A rede foi montada pensando nos testes das próximas etapas:
  * Possui ligações em mão dupla entre alguns setores (como `SECRETARIA` e `JURIDICO`, ou `COMPRAS` e `FINANCEIRO`) para simular devoluções de processos e testar a suspensão em sentido único.
  * Contém ciclos para garantir que a DFS e a BFS precisem controlar os vértices já visitados.
  * Deixa o setor `ARQUIVO` sem saídas (lista vazia), pois ele apenas recebe processos finalizados.

* **`criar_grafo_inicial()`**
  Instancia um objeto `Grafo`, percorre `SETORES` cadastrando cada vértice e depois percorre `ENCAMINHAMENTOS` adicionando cada aresta direcionada. Ao final, retorna o grafo preenchido para o menu principal.

* **Bloco `if __name__ == "__main__":`**
  Serve apenas para testar este módulo de forma isolada, sem interferir quando `dados.py` for importado pelos outros arquivos do grupo. Ele exibe a lista de adjacência inicial, testa a consulta em um setor comum (`PROTOCOLO`), em um setor sem saídas (`ARQUIVO`), em um setor inexistente (`ALMOXARIFADO`) e demonstra a suspensão do sentido `SECRETARIA -> JURIDICO` mantendo `JURIDICO -> SECRETARIA`.
