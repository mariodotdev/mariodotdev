[← Back to Mario’s profile](../README.md)

# 01 · How long does a one-millisecond wait last?

A timer can expire before your code gets another chance to run. This experiment measures the time between requesting a 1 ms delay and reaching the next clock reading in C++ and Node.js.

## Make a prediction

Suppose a C++ thread runs this loop to completion. Can it take more than a second?

```cpp
using namespace std::chrono_literals;

for (int i = 0; i < 1000; ++i) {
    std::this_thread::sleep_for(1ms);
}
```

<details>
<summary>Show the answer</summary>

Yes. Each call waits at least 1 ms. The thread may have to wait for CPU time after the timer expires. Those extra delays can add up across 1,000 calls.

The loop illustrates the idea. The measurement programs below collect 1,024 samples each and time each wait separately.

</details>

## What the programs measure

- [C++](./sleep.cpp) reads a monotonic clock before suspending the current thread and again when the call returns.
- [Node.js](./timer.mjs) reads a monotonic clock before scheduling a callback and again as the callback begins.

Both measurements include some overhead. The programs ran separately on Linux x86_64 with GCC 14.2 and Node.js 24.24.0. System load was uncontrolled.

## Results from the first run

![Recorded waits in C++ and Node.js. The largest C++ spike is sample 405.](../assets/timing.png)

Each line shows 64 consecutive waits, read from left to right. Read the lines from back to front. The chart compresses large deviations from 1 ms so that smaller variations remain visible.

| Program | Median | 99th percentile | Maximum | Waits over 2 ms |
| --- | ---: | ---: | ---: | ---: |
| [C++ data](./cpp.csv) | 1.086 ms | 2.180 ms | 113.428 ms | 14 of 1,024 |
| [Node.js data](./node.csv) | 1.088 ms | 2.973 ms | 6.620 ms | 13 of 1,024 |

The median describes a typical wait. At least 99% of the samples fell at or below the 99th percentile. The maximum is the longest wait we observed.

The two medians differed by just 0.002 ms. Yet C++ sample **#405** took **113.428 ms**. You can check the original value on line 406 of the C++ data file, counting the header.

## What the results tell us

Imagine a task that must resume within 2 ms. Both programs missed that deadline in this run. The 2 ms threshold is an example, separate from the 1 ms delay requested in the code.

The measurements show how long the waits lasted. They cannot explain the spike, predict a worst case, or establish which language is faster. To investigate the spike, we would need to record when the thread became ready to run and when it actually ran.

## Run it on Ubuntu

You’ll need a C++17 compiler such as g++, a recent version of Node.js, and Python 3. No additional packages are required for the scripts.

From the repository’s `lab` directory, check the published statistics with the [analysis script](./summary.py).

```bash
python3 summary.py cpp.csv node.csv
```

To collect new samples, run the following commands in the same directory. They leave the published data intact.

```bash
g++ -std=c++17 -O2 -pthread sleep.cpp -o sleep-test
./sleep-test > local-cpp.csv
node timer.mjs > local-node.csv
python3 summary.py local-cpp.csv local-node.csv
```

The script reports the sample count, median, 99th percentile, maximum, and sample number of the longest wait. To count waits over 2 ms separately, run this command for each file.

```bash
for file in local-cpp.csv local-node.csv; do
  awk 'NR > 1 && $1 > 2000000 {n++} END {print FILENAME, n+0}' "$file"
done
```

Your results will vary. Try a second run and compare the medians and the longest waits. Which changed more?

## Timer behavior

- [C++ reference for sleep_for](https://en.cppreference.com/w/cpp/thread/sleep_for) explains the minimum wait.
- [Node.js timer documentation](https://nodejs.org/api/timers.html#settimeoutcallback-delay-args) explains when a callback can run.
