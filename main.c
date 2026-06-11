#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "algorithms.h"
#include "timer.h"

int* generateRandomArray(int n) {
    int* arr = (int*)malloc(n * sizeof(int));
    for (int i = 0; i < n; i++) {
        arr[i] = rand() % 10000;
    }
    return arr;
}

int* copyArray(int* source, int n) {
    int* dest = (int*)malloc(n * sizeof(int));
    memcpy(dest, source, n * sizeof(int));
    return dest;
}

void runSortTest(const char* name, void (*sortFunc)(int*, int, int), int* arr, int n, int low, int high) {
    Timer timer;
    start_timer(&timer);
    sortFunc(arr, low, high);
    double time_taken = stop_timer(&timer);
    printf("%-15s | %f seconds\n", name, time_taken);
}

void bubbleSortWrapper(int* arr, int low, int high) {
    bubbleSort(arr, high - low + 1);
}

void runAllSorts(int n) {
    int* base_arr = generateRandomArray(n);

    printf("%-15s | %-16s\n", "Algorithm", "Time Taken");
    printf("----------------|-----------------\n");

    int* arr_bubble = copyArray(base_arr, n);
    runSortTest("Bubble Sort", bubbleSortWrapper, arr_bubble, n, 0, n - 1);
    free(arr_bubble);

    int* arr_merge = copyArray(base_arr, n);
    runSortTest("Merge Sort", mergeSort, arr_merge, n, 0, n - 1);
    free(arr_merge);
    
    int* arr_quick = copyArray(base_arr, n);
    runSortTest("Quick Sort", quickSort, arr_quick, n, 0, n - 1);
    free(arr_quick);

    free(base_arr);
}

int main() {
    printf("--- Mesmo Array ---\n");
    runAllSorts(1000);
    printf("\n");

    printf("--- Arrays de Tamanhos Diferentes ---\n");
    int sizes[] = {100, 300, 500, 1000, 10000};
    int num_sizes = sizeof(sizes) / sizeof(sizes[0]);

    for (int i = 0; i < num_sizes; i++) {
        printf("Vector Size: %d\n", sizes[i]);
        runAllSorts(sizes[i]);
        printf("\n");
    }

    return 0;
}
