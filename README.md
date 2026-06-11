# Para rodar:

```
gcc main.c algorithms.c timer.c -o sort_test && ./sort_test
```

# Relatório de Atividades: Análise de Algoritmos de Ordenação

## 1. Introdução

Este relatório apresenta as atividades realizadas para a implementação e análise de desempenho de três algoritmos clássicos de ordenação: **Bubble Sort**, **Merge Sort** e **Quick Sort**. O objetivo principal foi comparar a eficiência desses algoritmos em diferentes cenários de carga.

## 2. Metodologia

Foram realizados testes de ordenação utilizando vetores preenchidos com números inteiros aleatórios. Os tamanhos de vetores testados foram: 100, 300, 500, 1.000 e 10.000 elementos. Para cada teste, o tempo de execução foi medido em segundos utilizando uma estrutura de temporização de alta precisão.

## 3. Algoritmos Analisados

- **Bubble Sort:** Um algoritmo simples que percorre a lista repetidamente, comparando elementos adjacentes e trocando-os se estiverem na ordem errada. Possui complexidade $O(n^2)$.
- **Merge Sort:** Um algoritmo do tipo "dividir para conquistar" que divide a lista em sub-listas menores, ordena-as e depois as combina (merge). Possui complexidade $O(n \log n)$.
- **Quick Sort:** Também utiliza "dividir para conquistar", escolhendo um elemento como pivô e particionando os demais ao seu redor. Possui complexidade média $O(n \log n)$.

## 4. Resultados Obtidos

Abaixo, os tempos de execução registrados em um dos ciclos de testes (em segundos):

| Tamanho do Vetor | Bubble Sort | Merge Sort | Quick Sort |
| :--------------- | :---------- | :--------- | :--------- |
| 100              | 0.000028 s  | 0.000011 s | 0.000005 s |
| 300              | 0.000159 s  | 0.000031 s | 0.000019 s |
| 500              | 0.000413 s  | 0.000051 s | 0.000034 s |
| 1.000            | 0.001656 s  | 0.000110 s | 0.000078 s |
| 10.000           | 0.243852 s  | 0.002157 s | 0.001150 s |

## 5. Gráficos de Desempenho

Abaixo estão representados graficamente os resultados obtidos.

### 5.1 Evolução do Tempo por Tamanho de Vetor

O gráfico de linhas abaixo utiliza uma escala logarítmica para mostrar como o tempo de execução evolui em todas as 5 medições (100 a 10.000 elementos).

![Evolução do Desempenho](grafico_evolucao_completo.png)
_Figura 1: Evolução temporal dos algoritmos conforme o tamanho do vetor aumenta._

### 5.2 Comparativo para 10.000 Elementos

O gráfico de colunas evidencia a diferença de magnitude entre o Bubble Sort e os demais algoritmos para a carga máxima testada.

![Comparativo 10k](grafico_colunas_10k.png)
_Figura 2: Comparativo direto de desempenho para N=10.000._

## 6. Conclusão

Os testes confirmaram na prática as complexidades teóricas dos algoritmos. Enquanto o **Merge Sort** e o **Quick Sort** mantiveram tempos de execução extremamente baixos mesmo com 10.000 elementos, o **Bubble Sort** apresentou um crescimento quadrático no tempo de execução, tornando-se inviável para grandes volumes de dados. Entre os três, o **Quick Sort** demonstrou ser o mais performático na maioria dos testes realizados.
