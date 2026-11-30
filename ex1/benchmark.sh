#!/bin/sh
set -eu
gcc -O2 -fopenmp -o /tmp/contador_omp ex1/contador_omp.c
tempos="/tmp/tp2_tempos_$$"
trap 'rm -f "$tempos"' EXIT
printf '%-10s %-15s %-10s\n' Threads Tempo Speedup
base=
for threads in 1 2 4 8; do
    : > "$tempos"
    for repeticao in 1 2 3 4 5; do
        OMP_NUM_THREADS="$threads" /tmp/contador_omp | awk '/Tempo total:/ {print $3}' >> "$tempos"
    done
    melhor=$(awk 'NR == 1 || $1 < menor {menor = $1} END {printf "%.6f", menor}' "$tempos")
    if [ "$threads" -eq 1 ]; then base=$melhor; fi
    speedup=$(awk -v b="$base" -v t="$melhor" 'BEGIN {printf "%.2f", b/t}')
    printf '%-10s %-15s %-10s\n' "$threads" "$melhor" "$speedup"
done

