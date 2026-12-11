# AI Systems & Bare-Metal Benchmarks
Reproducible hardware-to-cloud systems benchmarks measuring CPU cache locality, SIMD vectorization, async concurrency, and low-latency vector retrieval.

## 01. The Memory Wall: Python Pointer Chasing vs. Contiguous C/SIMD Memory
- **Workload:** 2,000,000-element loat32 dot product
- **Bottleneck Measured:** L1/L2 cache misses from scattered PyObject heap pointers vs. contiguous SIMD vector instructions (NumPy).
