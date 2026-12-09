from collections import deque


def busca_em_largura(grafo, inicio):
    if inicio not in grafo:
        print("Esse vértice não existe no grafo.")
        return

    visitados = {inicio}
    fila = deque([inicio])
    ordem_visita = []

    while fila:
        vertice = fila.popleft()
        ordem_visita.append(vertice)

        for vizinho in grafo[vertice]:
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append(vizinho)

    return ordem_visita


def exibir_grafo(grafo):
    if not grafo:
        print("O grafo está vazio.")
        return

    print("\nLista de adjacência:")
    for vertice, vizinhos in grafo.items():
        print(f"{vertice}: {vizinhos}")


def main():
    grafo = {}

    while True:
        print("\n===== MENU DO GRAFO =====")
        print("1. Adicionar vértice")
        print("2. Adicionar aresta")
        print("3. Exibir grafo")
        print("4. Executar busca em largura (BFS)")
        print("5. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            vertice = input("Digite o nome do vértice: ").strip()

            if not vertice:
                print("O nome do vértice não pode ficar vazio.")
            elif vertice in grafo:
                print("Esse vértice já existe.")
            else:
                grafo[vertice] = []
                print(f"Vértice {vertice} adicionado.")

        elif opcao == "2":
            origem = input("Digite o vértice de origem: ").strip()
            destino = input("Digite o vértice de destino: ").strip()

            if origem not in grafo or destino not in grafo:
                print("Os dois vértices precisam existir. Adicione-os primeiro.")
            elif origem == destino:
                print("Não é possível adicionar uma aresta de um vértice para ele mesmo.")
            elif destino in grafo[origem]:
                print("Essa aresta já existe.")
            else:
                grafo[origem].append(destino)
                grafo[destino].append(origem)
                print(f"Aresta entre {origem} e {destino} adicionada.")

        elif opcao == "3":
            exibir_grafo(grafo)

        elif opcao == "4":
            if not grafo:
                print("Adicione vértices antes de executar a busca.")
                continue

            inicio = input("Digite o vértice inicial da busca: ").strip()
            resultado = busca_em_largura(grafo, inicio)

            if resultado is not None:
                print("Ordem de visita:", " -> ".join(resultado))

        elif opcao == "5":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida. Escolha uma opção de 1 a 5.")


if __name__ == "__main__":
    main()