import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    arr = np.asarray(A)
    n, m = arr.shape
    out = np.empty((m, n), dtype=arr.dtype)

    if n <= m:
        for i in range(n):
            out[:, i] = arr[i]
    else:
        for j in range(m):
            out[j] = arr[:, j]

    return out