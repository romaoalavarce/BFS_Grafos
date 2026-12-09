from collections import deque

def busca_em_largura(grafo, inicio):
    if inicio not in grafo:
        raise ValueError(f"O vértice inicial {inicio!r} não existe no grafo.")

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


# Grafo não direcionado representado por lista de adjacência
"""
grafo = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D", "E"],
    "D": ["B", "C"],
    "E": ["C"]
}
"""
grafo = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["D"]
}

inicio = "A"
resultado = busca_em_largura(grafo, inicio)

print(f"Ordem da busca a partir de {inicio}: {resultado}")