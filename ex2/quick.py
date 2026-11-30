#!/usr/bin/env python3
import random
import sys
import time


def partition(v, inicio, fim, cont):
    pivo_i = random.randint(inicio, fim)
    v[pivo_i], v[fim] = v[fim], v[pivo_i]
    pivo = v[fim]
    menor = inicio
    for i in range(inicio, fim):
        cont[0] += 1
        if v[i] <= pivo:
            v[menor], v[i] = v[i], v[menor]
            menor += 1
    v[menor], v[fim] = v[fim], v[menor]
    return menor


def quicksort(v, inicio, fim, comparacoes, chamadas):
    chamadas[0] += 1
    if inicio < fim:
        p = partition(v, inicio, fim, comparacoes)
        quicksort(v, inicio, p - 1, comparacoes, chamadas)
        quicksort(v, p + 1, fim, comparacoes, chamadas)


def quickselect(v, inicio, fim, k, comparacoes, chamadas):
    while inicio <= fim:
        chamadas[0] += 1
        if inicio == fim:
            return v[inicio]
        p = partition(v, inicio, fim, comparacoes)
        if p == k:
            return v[p]
        if k < p:
            fim = p - 1
        else:
            inicio = p + 1
    raise IndexError("k fora do intervalo")


def carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        return [int(x) for x in f.read().split()]


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else "/dados/numeros.txt"
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    dados = carregar(caminho)
    if not 1 <= k <= len(dados):
        raise ValueError(f"k deve estar entre 1 e {len(dados)}")

    a = dados.copy(); cmp_qs = [0]; calls_qs = [0]
    inicio = time.perf_counter()
    quicksort(a, 0, len(a) - 1, cmp_qs, calls_qs)
    tempo_qs = time.perf_counter() - inicio
    valor_qs = a[k - 1]

    b = dados.copy(); cmp_sel = [0]; calls_sel = [0]
    inicio = time.perf_counter()
    valor_sel = quickselect(b, 0, len(b) - 1, k - 1, cmp_sel, calls_sel)
    tempo_sel = time.perf_counter() - inicio

    print(f"Números: {len(dados)}")
    print(f"QuickSort: {valor_qs}; comparações={cmp_qs[0]}; chamadas={calls_qs[0]}; tempo={tempo_qs:.6f}s")
    print(f"QuickSelect ({k}º menor): {valor_sel}; comparações={cmp_sel[0]}; chamadas={calls_sel[0]}; tempo={tempo_sel:.6f}s")
    print(f"Resultados iguais: {valor_qs == valor_sel}")


if __name__ == "__main__":
    main()
