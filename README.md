# TP2 - Projeto de Bloco: Ciência da Computação

Implementações próprias dos seis exercícios sobre assincronismo, algoritmos, estruturas de dados e programação dinâmica. Os programas foram preparados para a imagem Docker do curso e usam os arquivos disponíveis em `/dados`.

## Ambiente

```sh
docker pull leogloriainfnet/tp-ciencia-computacao
docker run -it --rm -v "$(pwd):/home/aluno/trabalho" leogloriainfnet/tp-ciencia-computacao
```

No terminal do contêiner, entre em `/home/aluno/trabalho`. Para editar os arquivos, use `vi`/`vim` ou `nano`, conforme as regras do trabalho.

## Executar

```sh
python3 ex1/contador_async.py
gcc -O2 -fopenmp -o /tmp/contador_omp ex1/contador_omp.c
OMP_NUM_THREADS=1 /tmp/contador_omp
OMP_NUM_THREADS=2 /tmp/contador_omp
OMP_NUM_THREADS=4 /tmp/contador_omp
OMP_NUM_THREADS=8 /tmp/contador_omp
sh ex1/benchmark.sh
python3 ex2/quick.py
python3 ex3/lista_dupla.py
python3 ex4/labirinto.py
python3 ex5/mochila.py
LIMITE=2 python3 ex6/histograma.py
```

Os programas dos exercícios 2, 4, 5 e 6 aceitam o caminho do arquivo como argumento. O exercício 2 também aceita `k`; o exercício 6 usa `LIMITE` em segundos para limitar a solução quadrática.

## Conteúdo

| Diretório | Arquivo | Tema |
|---|---|---|
| `ex1/` | `contador_async.py`, `contador_omp.c` | asyncio e OpenMP |
| `ex2/` | `quick.py` | QuickSort e QuickSelect sem `sort()`/`sorted()` |
| `ex3/` | `lista_dupla.py` | Lista duplamente encadeada |
| `ex4/` | `labirinto.py` | Backtracking recursivo |
| `ex5/` | `mochila.py` | Mochila 0/1 recursiva e memoizada |
| `ex6/` | `histograma.py` | Maior retângulo: O(n²) e pilha monotônica O(n) |
| `relatorio/` | `relatorio.pdf` | Relatório com metodologia, resultados e respostas |
| `saidas/` | arquivos `.txt` | Registros das execuções |

Os tempos dependem do hardware, carga e cache do sistema. As tabelas do relatório descrevem as medições observadas neste contêiner.
