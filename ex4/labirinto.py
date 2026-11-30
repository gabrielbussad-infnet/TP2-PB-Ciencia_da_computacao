#!/usr/bin/env python3
import sys

DIRECOES = ((-1, 0), (1, 0), (0, -1), (0, 1))

def encontrar_grade(grade):
    inicio = fim = None
    for r, linha in enumerate(grade):
        for c, celula in enumerate(linha):
            if celula == "S": inicio = (r, c)
            elif celula == "E": fim = (r, c)
    if inicio is None or fim is None: raise ValueError("Labirinto precisa conter S e E")
    visitados = set(); caminho = []; chamadas = [0]; retrocessos = [0]
    linhas, colunas = len(grade), len(grade[0])
    def buscar(r, c):
        chamadas[0] += 1
        if not (0 <= r < linhas and 0 <= c < colunas): return False
        if grade[r][c] == "#" or (r, c) in visitados: return False
        visitados.add((r, c)); caminho.append((r, c))
        if (r, c) == fim: return True
        for dr, dc in DIRECOES:
            if buscar(r + dr, c + dc): return True
        caminho.pop(); retrocessos[0] += 1
        return False
    return buscar(*inicio), caminho, chamadas[0], retrocessos[0]

def main():
    caminho_arquivo = sys.argv[1] if len(sys.argv) > 1 else "/dados/labirinto.txt"
    with open(caminho_arquivo, encoding="utf-8") as f:
        grade = [list(linha.rstrip("\n")) for linha in f if linha.strip()]
    if not grade or any(len(linha) != len(grade[0]) for linha in grade):
        raise ValueError("A grade do labirinto deve ser retangular")
    encontrou, caminho, chamadas, retrocessos = encontrar_grade(grade)
    if encontrou:
        for r, c in caminho:
            if grade[r][c] not in "SE": grade[r][c] = "."
    print("Caminho encontrado:", encontrou)
    if encontrou:
        print("Posições no caminho:", len(caminho))
        print("\n".join("".join(linha) for linha in grade))
    print(f"Chamadas recursivas: {chamadas}; retrocessos: {retrocessos}")

if __name__ == "__main__": main()
