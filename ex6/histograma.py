#!/usr/bin/env python3
import os
import signal
import sys
import time

class TempoEsgotado(Exception): pass
def alarm_handler(_s, _f): raise TempoEsgotado

def carregar(caminho):
    with open(caminho, encoding="utf-8") as f: valores = [int(x) for x in f.read().split()]
    if valores and valores[0] == len(valores) - 1: valores = valores[1:]
    return valores

def quadratica(alturas):
    melhor = 0
    for i, altura in enumerate(alturas):
        esquerda = i
        while esquerda > 0 and alturas[esquerda - 1] >= altura: esquerda -= 1
        direita = i
        while direita + 1 < len(alturas) and alturas[direita + 1] >= altura: direita += 1
        melhor = max(melhor, altura * (direita - esquerda + 1))
    return melhor

def linear(alturas):
    pilha = []; melhor = 0
    for i in range(len(alturas) + 1):
        atual = alturas[i] if i < len(alturas) else 0
        while pilha and alturas[pilha[-1]] > atual:
            altura = alturas[pilha.pop()]
            inicio = pilha[-1] + 1 if pilha else 0
            melhor = max(melhor, altura * (i - inicio))
        pilha.append(i)
    return melhor

def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "/dados/histograma/hist_100000.txt"
    alturas = carregar(arquivo)
    limite = int(os.environ.get("LIMITE", "2"))
    signal.signal(signal.SIGALRM, alarm_handler); signal.alarm(limite)
    t = time.perf_counter()
    try:
        area_lenta = quadratica(alturas); tempo_lento = time.perf_counter() - t
        lenta = f"{area_lenta}; {tempo_lento:.6f}s"
    except TempoEsgotado:
        lenta = f"interrompida após {limite}s (limite configurado)"
    finally: signal.alarm(0)
    t = time.perf_counter(); area_rapida = linear(alturas); tempo_rapido = time.perf_counter() - t
    print(f"Barras: {len(alturas)}")
    print(f"O(n²): {lenta}")
    print(f"Pilha monotônica: área={area_rapida}; tempo={tempo_rapido:.6f}s")

if __name__ == "__main__": main()
