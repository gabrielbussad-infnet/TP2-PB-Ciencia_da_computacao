#!/usr/bin/env python3

import asyncio
import glob
import os
import sys
import time

DIRETORIO = "/dados/arquivos"


def contar(caminho):
    linhas = 0
    palavras = 0
    with open(caminho, encoding="utf-8", errors="replace") as arquivo:
        for linha in arquivo:
            linhas += 1
            palavras += len(linha.split())
    return os.path.basename(caminho), linhas, palavras


async def processar(caminho):
    return await asyncio.to_thread(contar, caminho)


async def main():
    caminhos = sorted(glob.glob(os.path.join(DIRETORIO, "*.txt")))
    if not caminhos:
        raise FileNotFoundError(f"Nenhum arquivo .txt encontrado em {DIRETORIO}")

    inicio = time.perf_counter()
    resultados = await asyncio.gather(*(processar(c) for c in caminhos))
    duracao = time.perf_counter() - inicio

    for nome, linhas, palavras in resultados:
        print(f"{nome}\nLinhas: {linhas}\nPalavras: {palavras}\n")
    print(f"Arquivos processados: {len(resultados)}")
    print(f"Total de linhas: {sum(r[1] for r in resultados)}")
    print(f"Total de palavras: {sum(r[2] for r in resultados)}")
    print(f"Tempo total: {duracao:.6f} segundos")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (OSError, UnicodeError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        raise SystemExit(1)

