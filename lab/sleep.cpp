#include <array>
#include <chrono>
#include <iostream>
#include <thread>

int main() {
    using namespace std::chrono;
    std::array<long long, 1024> samples{};
    for (auto& ns : samples) {
        const auto start = steady_clock::now();
        std::this_thread::sleep_for(1ms);
        ns = duration_cast<nanoseconds>(steady_clock::now() - start).count();
    }
    std::cout << "elapsed_ns\n";
    for (auto ns : samples) std::cout << ns << '\n';
}
