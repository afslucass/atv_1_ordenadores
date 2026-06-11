#ifndef TIMER_H
#define TIMER_H

#include <time.h>

typedef struct {
    clock_t start;
    clock_t end;
} Timer;

void start_timer(Timer* timer);
double stop_timer(Timer* timer);

#endif
