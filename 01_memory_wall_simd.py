import time
import numpy as np

N = 2_000_000
py_a = [float(i) for i in range(N)]
py_b = [float(i) for i in range(N)]
np_a = np.arange(N, dtype=np.float32)
np_b = np.arange(N, dtype=np.float32)

t0 = time.perf_counter()
dot_py = sum(x * y for x, y in zip(py_a, py_b))
t_py = (time.perf_counter() - t0) * 1000

t0 = time.perf_counter()
dot_np = float(np.dot(np_a, np_b))
t_np = (time.perf_counter() - t0) * 1000

print(f"Python Pointer-Chasing Dot Product: {t_py:.2f} ms")
print(f"Contiguous C/SIMD Vector Dot Product: {t_np:.2f} ms ({t_py / t_np:.1f}x faster)")
