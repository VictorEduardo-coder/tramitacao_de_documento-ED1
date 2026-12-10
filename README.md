# Projeto Final de Estruturas de Dados I — Tema 3
**Sistema de Tramitação de Documentos entre Setores Administrativos**

---

## Como Executar o Projeto

Certifique-se de ter o **Python 3** instalado e todos os arquivos na mesma pasta (`grafo.py`, `dados.py`, `buscas.py`, `regras.py` e `main.py`). No terminal, execute:

```bash
python main.py
```

---

## Estrutura dos Arquivos

### 1. `grafo.py`

Reúne a classe `Grafo` e a função de consulta de vizinhos. Como o envio de um documento de um setor para outro depende do sentido permitido, o grafo foi implementado como **direcionado** e sem pesos.

#### Classe `Grafo`

* **`__init__(self)`**: Cria o dicionário interno `self._adj`, que armazena a lista de adjacência. Cada chave do dicionário é o nome de um setor cadastrado e o valor associado é uma lista com os setores que podem receber documentos dele.
* **`tem_vertice(self, vertice)`**: Verifica se um setor já está cadastrado no dicionário `self._adj`, retornando `True` ou `False`.
* **`adicionar_vertice(self, vertice)`**: Cadastra um novo setor no grafo com uma lista de saídas inicialmente vazia. Antes de inserir, confere se o valor não é nulo, vazio ou repetido. Se não puder cadastrar, retorna `False` sem alterar o grafo.
* **`tem_aresta(self, origem, destino)`**: Confere se os dois setores existem e se já há um encaminhamento ativo saindo de `origem` para `destino`.
* **`adicionar_aresta(self, origem, destino)`**: Registra a permissão de encaminhamento de `origem` para `destino`. O método impede ligações envolvendo setores inexistentes, laços de um setor para ele mesmo (`origem == destino`) e arestas duplicadas. Como o grafo é direcionado, o destino entra apenas na lista de `origem`.
* **`remover_aresta(self, origem, destino)`**: Remove `destino` da lista de adjacência de `origem`. Na prática, essa operação aplica a regra do Tema 3 de suspender um encaminhamento em um único sentido: se existir o caminho inverso (`destino` para `origem`), ele continua funcionando normalmente.
* **`vertices(self)`**: Devolve uma lista com todos os setores cadastrados no grafo. É útil para listagens no menu e conferência dos dados carregados.
* **`vizinhos(self, vertice)`**: Devolve uma cópia (`list(...)`) da lista de setores para os quais `vertice` pode encaminhar documentos na configuração atual. Retornar uma cópia evita que alterações externas modifiquem acidentalmente `self._adj`, além de manter o formato esperado pelas buscas em profundidade (DFS) e em largura (BFS).

#### Função `consultar_vizinhos(grafo, setor)`

Atende diretamente ao **Requisito 2** do projeto:
1. Primeiro verifica com `tem_vertice` se o setor informado existe. Caso não exista, avisa no terminal e retorna `None`.
2. Se existir, busca os vizinhos de saída atuais. Quando a lista está vazia, informa que o setor não possui encaminhamentos disponíveis no momento; caso contrário, imprime os destinos separados por vírgula e retorna a lista encontrada.

---

### 2. `dados.py`

Define os dados fictícios iniciais e entrega o grafo pronto para ser usado pelo restante do programa assim que ele inicia.

* **`SETORES`**: Lista com **10 setores** administrativos (dentro da faixa pedida de 8 a 12 vértices): `PROTOCOLO`, `SECRETARIA`, `JURIDICO`, `RH`, `TI`, `COMPRAS`, `FINANCEIRO`, `AUDITORIA`, `DIRETORIA` e `ARQUIVO`. Os nomes foram mantidos sem acentos para facilitar a digitação no menu do terminal.
* **`ENCAMINHAMENTOS`**: Lista de pares `(origem, destino)` com as **20 ligações iniciais**. A rede foi montada pensando nos testes das próximas etapas:
  * Possui ligações em mão dupla entre alguns setores (como `SECRETARIA` e `JURIDICO`, ou `COMPRAS` e `FINANCEIRO`) para simular devoluções de processos e testar a suspensão em sentido único.
  * Contém ciclos para garantir que a DFS e a BFS precisem controlar os vértices já visitados.
  * Deixa o setor `ARQUIVO` sem saídas (lista vazia), pois ele apenas recebe processos finalizados.
* **`criar_grafo_inicial()`**: Instancia um objeto `Grafo`, percorre `SETORES` cadastrando cada vértice e depois percorre `ENCAMINHAMENTOS` adicionando cada aresta direcionada. Ao final, retorna o grafo preenchido para o menu principal.

---

### 3. `buscas.py`

Implementa as estruturas lineares dinâmicas da disciplina e os algoritmos de percurso (**Requisitos 3 e 4**):

* **`Pilha` e `Fila` (com classe `No`)**: Estruturas encadeadas implementadas manualmente com operações `empilhar`/`desempilhar` (LIFO) e `enfileirar`/`desenfileirar` (FIFO).
* **`dfs_alcancaveis(grafo, origem)`**: Realiza a Busca em Profundidade iterativa utilizando `Pilha` e um conjunto `visitados` para evitar loops em ciclos, retornando todos os setores alcançáveis a partir de `origem`.
* **`bfs_caminho_minimo(grafo, origem, destino)`**: Realiza a Busca em Largura utilizando `Fila` e um dicionário `anterior` para reconstruir o trajeto com o menor número de repasses entre `origem` e `destino`, retornando `(caminho, numero_de_arestas)` ou `None` caso não exista rota.

---

### 4. `regras.py`

Centraliza a regra de negócio específica do Tema 3 e validações de estado:

* **`suspender_encaminhamento(grafo, origem, destino)`**: Verifica se ambos os setores existem e se há encaminhamento ativo de `origem` para `destino`. Em caso positivo, remove apenas a aresta direcionada correspondente via `grafo.remover_aresta(origem, destino)`, fazendo com que consultas de vizinhos, BFS e DFS passem a respeitar a restrição imediatamente.

---

### 5. `main.py`

Implementa a interface interativa via linha de comando (**Requisito 5**), integrando todos os módulos e fornecendo opções para listar a rede, consultar vizinhos, executar DFS, calcular caminho mínimo com BFS, suspender encaminhamentos e restaurar os dados iniciais.

---

## Validação e Cenários de Teste

Abaixo estão documentadas as entradas e saídas obtidas na execução dos cenários obrigatórios e casos especiais no terminal.

### Cenário 1 — Consulta de vizinhos e caminho mínimo inicial (BFS)

**Entrada:**
* Opção `2` -> Setor: `PROTOCOLO`
* Opção `4` -> Origem: `PROTOCOLO` | Destino: `ARQUIVO`

**Saída no terminal:**
```text
Escolha uma opção: 2
Informe o nome do setor: PROTOCOLO
Encaminhamentos disponíveis a partir de PROTOCOLO: SECRETARIA, RH, TI

Escolha uma opção: 4
Informe o setor de origem: PROTOCOLO
Informe o setor de destino: ARQUIVO

Caminho mínimo encontrado (3 repasse(s)):
PROTOCOLO -> SECRETARIA -> DIRETORIA -> ARQUIVO
```

---

### Cenário 2 — Mudança de estado (suspensão de encaminhamento) e recálculo de rota

Suspensão do encaminhamento direto `SECRETARIA -> DIRETORIA` e nova solicitação de caminho mínimo entre `PROTOCOLO` e `ARQUIVO`, obrigando o algoritmo a encontrar uma rota alternativa.

**Entrada:**
* Opção `5` -> Origem: `SECRETARIA` | Destino: `DIRETORIA`
* Opção `2` -> Setor: `SECRETARIA`
* Opção `4` -> Origem: `PROTOCOLO` | Destino: `ARQUIVO`

**Saída no terminal:**
```text
Escolha uma opção: 5
Informe o setor de origem do encaminhamento: SECRETARIA
Informe o setor de destino do encaminhamento: DIRETORIA
Encaminhamento de 'SECRETARIA' para 'DIRETORIA' foi suspenso.

Escolha uma opção: 2
Informe o nome do setor: SECRETARIA
Encaminhamentos disponíveis a partir de SECRETARIA: JURIDICO, COMPRAS

Escolha uma opção: 4
Informe o setor de origem: PROTOCOLO
Informe o setor de destino: ARQUIVO

Caminho mínimo encontrado (4 repasse(s)):
PROTOCOLO -> SECRETARIA -> JURIDICO -> DIRETORIA -> ARQUIVO
```

---

### Cenário 3 — Destino inalcançável e origem igual ao destino

Teste de rota impossível (a partir de `ARQUIVO`, que não possui saídas, até `PROTOCOLO`) e teste quando o documento já está no setor de destino.

**Entrada:**
* Opção `4` -> Origem: `ARQUIVO` | Destino: `PROTOCOLO`
* Opção `4` -> Origem: `TI` | Destino: `TI`

**Saída no terminal:**
```text
Escolha uma opção: 4
Informe o setor de origem: ARQUIVO
Informe o setor de destino: PROTOCOLO
Não há caminho disponível de 'ARQUIVO' para 'PROTOCOLO' com os encaminhamentos atuais.

Escolha uma opção: 4
Informe o setor de origem: TI
Informe o setor de destino: TI
O documento já se encontra no setor de destino ('TI').
```

---

### Cenário 4 — Teste da Busca em Profundidade (DFS de setores alcançáveis)

Verificação de todos os setores alcançáveis a partir de `FINANCEIRO` garantindo visita única mesmo na presença de ciclos (`FINANCEIRO -> COMPRAS -> JURIDICO -> SECRETARIA -> ...`).

**Entrada:**
* Opção `3` -> Origem: `FINANCEIRO`

**Saída no terminal:**
```text
Escolha uma opção: 3
Informe o setor de origem: FINANCEIRO
Setores alcançáveis a partir de 'FINANCEIRO' (6):
AUDITORIA -> DIRETORIA -> ARQUIVO -> JURIDICO -> SECRETARIA -> COMPRAS
```

---

### Cenário 5 — Consulta e operações com ID/Setor inexistente

Validação do tratamento de erro ao informar um setor não cadastrado (`ALMOXARIFADO`) nas operações de consulta, busca e suspensão.

**Entrada:**
* Opção `2` -> Setor: `ALMOXARIFADO`
* Opção `3` -> Origem: `ALMOXARIFADO`
* Opção `4` -> Origem: `ALMOXARIFADO` | Destino: `ARQUIVO`
* Opção `5` -> Origem: `ALMOXARIFADO` | Destino: `ARQUIVO`

**Saída no terminal:**
```text
Escolha uma opção: 2
Informe o nome do setor: ALMOXARIFADO
Setor 'ALMOXARIFADO' não encontrado.

Escolha uma opção: 3
Informe o setor de origem: ALMOXARIFADO
Erro: Setor 'ALMOXARIFADO' não encontrado.

Escolha uma opção: 4
Informe o setor de origem: ALMOXARIFADO
Informe o setor de destino: ARQUIVO
Erro: Setor 'ALMOXARIFADO' não encontrado.

Escolha uma opção: 5
Informe o setor de origem do encaminhamento: ALMOXARIFADO
Informe o setor de destino do encaminhamento: ARQUIVO
Erro: O setor 'ALMOXARIFADO' não existe.
```
