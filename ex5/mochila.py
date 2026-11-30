#!/usr/bin/env python3
from functools import lru_cache
import sys
import time

def carregar(nome):
    with open(nome, encoding="utf-8") as f:
        linhas = [linha.split() for linha in f if linha.strip()]
    n, capacidade = map(int, linhas[0])
    itens = [(p[0], int(p[1]), int(p[2])) for p in linhas[1:1+n]]
    return itens, capacidade

def resolver(itens, capacidade):
    n = len(itens); chamadas = [0]
    def rec(i, restante):
        chamadas[0] += 1
        if i == n or restante == 0: return 0
        nome, peso, valor = itens[i]
        sem = rec(i + 1, restante)
        if peso > restante: return sem
        return max(sem, valor + rec(i + 1, restante - peso))
    t = time.perf_counter(); valor_rec = rec(0, capacidade); tempo_rec = time.perf_counter() - t
    @lru_cache(None)
    def dp(i, restante):
        if i == n or restante == 0: return 0
        _, peso, valor = itens[i]
        sem = dp(i + 1, restante)
        return sem if peso > restante else max(sem, valor + dp(i + 1, restante - peso))
    t = time.perf_counter(); valor_dp = dp(0, capacidade); tempo_dp = time.perf_counter() - t
    estados = dp.cache_info().currsize
    escolhidos = []; i = 0; restante = capacidade
    while i < n and restante:
        _, peso, val_item = itens[i]
        if peso <= restante and dp(i, restante) == val_item + dp(i + 1, restante - peso):
            escolhidos.append(itens[i][0]); restante -= peso
        i += 1
    print(f"Capacidade: {capacidade}; itens: {n}")
    print(f"Recursivo: valor={valor_rec}; chamadas={chamadas[0]}; tempo={tempo_rec:.6f}s")
    print(f"Memoização: valor={valor_dp}; estados={estados}; tempo={tempo_dp:.6f}s")
    print("Itens escolhidos:", ", ".join(escolhidos))

if __name__ == "__main__":
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "/dados/mochila.txt"
    resolver(*carregar(arquivo))
