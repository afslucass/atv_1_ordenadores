#include "timer.h"

void start_timer(Timer* timer) {
    timer->start = clock();
}

double stop_timer(Timer* timer) {
    timer->end = clock();
    return ((double)(timer->end - timer->start)) / CLOCKS_PER_SEC;
}
