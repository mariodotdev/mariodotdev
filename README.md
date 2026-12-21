<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/timing.png">
  <img src="./assets/timing.gif" width="100%" alt="How long is 1 ms? Across 1,024 samples each on Linux, the median wait was 1.086 ms in C++ and 1.088 ms in Node.js.">
</picture>

# Mario Di Cristofano

**Web developer · Rome, Italy** · [LinkedIn](https://www.linkedin.com/in/mario-di-cristofano-b485b8321)

I build web applications with **TypeScript** and **JavaScript**. I use **React** and **Next.js** for the interface, and **Node.js** and **NestJS** for APIs.

**When I click a button, where does the time go?** I want to follow a request from the browser, through the network, down to the moment Linux schedules a thread.

## The spike behind the banner

Each line above represents 64 waits. In the C++ run, the median was **1.086 ms**. Sample **#405** took **113.428 ms**. What happened during that gap?

[Explore the experiment](./lab/README.md) · [C++ source](./lab/sleep.cpp) · [Node.js source](./lab/timer.mjs)

## What I want to learn next

I’m starting with **C++**, **Linux (Ubuntu)** and **networking**. My first goal is to send a message between two local processes over TCP and measure the round trip.

Longer term, I want to explore low-latency systems, high-performance computing (HPC) and embedded software.

---

For permissions and restrictions, see each repository’s license and disclaimer. Please ask before commercial use or redistribution.
