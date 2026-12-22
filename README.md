<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/timing.png">
  <img src="./assets/timing.gif" width="100%" alt="Recorded waits on Linux. For a requested delay of 1 ms, the median was 1.086 ms in C++ and 1.088 ms in Node.js.">
</picture>

# Mario Di Cristofano

**Web developer · Rome, Italy** · [LinkedIn](https://www.linkedin.com/in/mario-di-cristofano-b485b8321)

I build web applications with TypeScript and JavaScript. I use React and Next.js for user interfaces and Node.js and NestJS for APIs.

One question keeps drawing me deeper into systems programming. **What happens between a click and a response?**

## Below the Surface

I’m learning C++ on Linux by exploring questions that come up in web development. The first is about timers.

### 01 · How long does a one-millisecond wait last?

In one run on Linux, a C++ thread requested a 1 ms pause 1,024 times. The median wait was **1.086 ms**, but sample **#405** took **113.428 ms**.

What can a timer guarantee, and what can we learn from a single long wait?

[Explore the experiment and run it yourself →](./lab/README.md)

## What I’m learning next

My next goal is to measure how long a message takes to travel between two processes over TCP and back on Ubuntu. Over time, I want to explore low-latency systems, high-performance computing (HPC), and embedded software.

---

Please check each repository’s license and disclaimer and ask for permission before commercial use or redistribution.
