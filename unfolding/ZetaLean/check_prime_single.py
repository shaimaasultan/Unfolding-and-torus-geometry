"""Test the single-function inequality at fixed widths and with a sparse prime subset."""
import math
import numpy as np
from check_prime_correlation import correlations, prime_logs


def test_windows(logs, h, last):
    rows = [correlations(logs, n, h/2) for n in range(last+1)]
    failures = [n for n, (*_, b, a) in enumerate(rows) if b > a+1e-9]
    print(f'h={h:.8f}, cells 0..{last}, failures {failures}')
    return failures


if __name__ == '__main__':
    widths = [(1/math.pi,44), (.2,70), (.4,35), (.6,23)]
    logs = prime_logs(math.ceil(math.exp(max((n+2)*h for h,n in widths))))
    for h,last in widths:
        test_windows(logs,h,last)
    sparse = np.log(np.array([101.,103.,10007.,10009.,1000003.,1000033.]))
    assert np.isin(sparse,logs).all()
    print('Six-prime subset')
    failures = test_windows(sparse,1/math.pi,44)
    assert {14,28,43}.issubset(failures)
