BASELINE_SOURCE = '''import numpy as np

def finite_difference(values, _unused=None):
    """Scalar loop 1D central finite difference. This is the baseline, not the trusted reference."""
    n = values.shape[0]
    out = np.empty(max(n - 2, 0), dtype=values.dtype)
    for i in range(1, n - 1):
        out[i - 1] = (values[i + 1] - values[i - 1]) * 0.5
    return out
'''

ENTRY_POINT = "finite_difference"
OPERATOR_NAME = "finite-difference"
