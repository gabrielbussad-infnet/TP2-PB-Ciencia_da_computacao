#define _POSIX_C_SOURCE 200809L
#include <dirent.h>
#include <omp.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define DIRETORIO "/dados/arquivos"
#define BLOCO 65536

typedef struct { char nome[256]; long linhas, palavras; } Resultado;

static int comparar(const void *a, const void *b) {
    return strcmp(((const Resultado *)a)->nome, ((const Resultado *)b)->nome);
}

static void contar(Resultado *r) {
    char caminho[512];
    snprintf(caminho, sizeof caminho, "%s/%s", DIRETORIO, r->nome);
    FILE *f = fopen(caminho, "rb");
    if (!f) { perror(caminho); return; }
    unsigned char bloco[BLOCO];
    int dentro = 0;
    size_t n;
    while ((n = fread(bloco, 1, sizeof bloco, f)) > 0) {
        for (size_t i = 0; i < n; i++) {
            unsigned char c = bloco[i];
            if (c == '\n') r->linhas++;
            if (c == ' ' || c == '\t' || c == '\n' || c == '\r' || c == '\f' || c == '\v') dentro = 0;
            else if (!dentro) { r->palavras++; dentro = 1; }
        }
    }
    fclose(f);
}

int main(void) {
    DIR *d = opendir(DIRETORIO);
    if (!d) { perror(DIRETORIO); return 1; }
    Resultado *itens = NULL;
    size_t n = 0, capacidade = 0;
    struct dirent *entrada;
    while ((entrada = readdir(d))) {
        size_t tam = strlen(entrada->d_name);
        if (tam < 4 || strcmp(entrada->d_name + tam - 4, ".txt") != 0) continue;
        if (n == capacidade) { capacidade = capacidade ? capacidade * 2 : 16; itens = realloc(itens, capacidade * sizeof *itens); }
        memset(&itens[n], 0, sizeof itens[n]);
        snprintf(itens[n].nome, sizeof itens[n].nome, "%s", entrada->d_name);
        n++;
    }
    closedir(d);
    qsort(itens, n, sizeof *itens, comparar);
    double inicio = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 1)
    for (size_t i = 0; i < n; i++) contar(&itens[i]);
    double duracao = omp_get_wtime() - inicio;
    long linhas = 0, palavras = 0;
    for (size_t i = 0; i < n; i++) {
        printf("%s\nLinhas: %ld\nPalavras: %ld\n\n", itens[i].nome, itens[i].linhas, itens[i].palavras);
        linhas += itens[i].linhas; palavras += itens[i].palavras;
    }
    printf("Arquivos processados: %zu\nTotal de linhas: %ld\nTotal de palavras: %ld\n", n, linhas, palavras);
    printf("Threads: %d\nTempo total: %.6f segundos\n", omp_get_max_threads(), duracao);
    free(itens);
    return 0;
}

