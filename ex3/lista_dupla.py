#!/usr/bin/env python3
from time import perf_counter

class No:
    def __init__(self, valor):
        self.valor = valor
        self.anterior = None
        self.proximo = None

class ListaDupla:
    def __init__(self):
        self.inicio = self.fim = None
        self.tamanho = 0
    def inserir_inicio(self, valor):
        no = No(valor)
        no.proximo = self.inicio
        if self.inicio: self.inicio.anterior = no
        else: self.fim = no
        self.inicio = no; self.tamanho += 1
    def inserir_final(self, valor):
        no = No(valor); no.anterior = self.fim
        if self.fim: self.fim.proximo = no
        else: self.inicio = no
        self.fim = no; self.tamanho += 1
    def buscar(self, valor):
        atual = self.inicio
        while atual and atual.valor != valor: atual = atual.proximo
        return atual
    def remover(self, valor):
        no = self.buscar(valor)
        if no is None: return False
        if no.anterior: no.anterior.proximo = no.proximo
        else: self.inicio = no.proximo
        if no.proximo: no.proximo.anterior = no.anterior
        else: self.fim = no.anterior
        self.tamanho -= 1
        return True
    def frente(self):
        valores = []; atual = self.inicio
        while atual: valores.append(str(atual.valor)); atual = atual.proximo
        return " → ".join(valores)
    def tras(self):
        valores = []; atual = self.fim
        while atual: valores.append(str(atual.valor)); atual = atual.anterior
        return " → ".join(valores)

def medir_busca(lista, valor, repeticoes=100):
    inicio = perf_counter()
    for _ in range(repeticoes): lista.buscar(valor)
    return (perf_counter() - inicio) / repeticoes * 1000

def main():
    lista = ListaDupla()
    for valor in (10, 20, 30, 40, 50): lista.inserir_final(valor)
    lista.remover(30)
    print("Frente:", lista.frente())
    print("Trás:  ", lista.tras())
    grande = ListaDupla()
    for valor in range(100_000): grande.inserir_final(valor)
    for nome, valor in (("início", 10), ("meio", 50_000), ("fim", 99_990)):
        print(f"Busca {nome} ({valor}): {medir_busca(grande, valor):.6f} ms por busca")

if __name__ == "__main__": main()
