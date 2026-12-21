[← Mario Di Cristofano](../README.md)

# How long is a one-millisecond wait?

Two short programs request a 1 ms delay 1,024 times each. One blocks a C++ thread. The other schedules a Node.js callback. Both measure elapsed time from just before the request to the first clock reading after it returns or fires.

![Stacked traces of elapsed times for C++ and Node.js](../assets/timing.png)

### One run on Linux x86_64

| Program | Median | 99th percentile | Maximum | Raw samples |
| --- | ---: | ---: | ---: | --- |
| [C++17](sleep.cpp) | 1.086 ms | 2.180 ms | 113.428 ms | [cpp.csv](cpp.csv) |
| [Node.js](timer.mjs) | 1.088 ms | 2.973 ms | 6.620 ms | [node.csv](node.csv) |

The most interesting row in the C++ file is **sample 405** (line 406 including the header). The clock advanced by **113,427,928 ns**. A median alone would hide that pause.

Each panel reads from back to front, with 64 consecutive samples per line, left to right. The seventh orange line contains sample 405 at position 21. Height shows deviation from 1 ms on a compressed scale, using `sign(d) × log10(1 + 100 × abs(d))` for deviation d in milliseconds. Lines can obscure each other. The moving highlight is decorative.

### What can we infer?

[std::this_thread::sleep_for](https://en.cppreference.com/w/cpp/thread/sleep_for) specifies a minimum wait. A thread can still wait for CPU time after its timer expires. [Node.js timers](https://nodejs.org/api/timers.html#settimeoutcallback-delay-args) schedule callbacks without promising an exact firing time. Two callbacks here arrived in less than 1 ms.

These programs exercise different mechanisms. They ran sequentially in a Linux execution environment with uncontrolled load, using GCC 14.2 and Node.js 24.24.0. No warm-up samples were discarded. Neither program records scheduler events, so the cause of the long pause is unknown. This run cannot establish which language is faster or predict worst-case latency.

### Repeat on Ubuntu

With g++, Node.js and Python 3 installed, run these commands from this directory. The new files leave the original samples intact.

```bash
g++ -std=c++17 -O2 -pthread sleep.cpp -o sleep-test
./sleep-test > local-cpp.csv
node timer.mjs > local-node.csv
python3 summary.py local-cpp.csv local-node.csv
```

To check the published numbers, run `python3 summary.py cpp.csv node.csv`. The median averages the two middle readings. The 99th percentile uses nearest rank.

### Next question

How much of a long wait occurs after the thread becomes runnable? A follow-up could record scheduler wake-ups and context switches alongside the elapsed times, then compare the outliers with the trace.

[Linux timer notes](https://man7.org/linux/man-pages/man2/nanosleep.2.html) · [Back to profile](../README.md)
