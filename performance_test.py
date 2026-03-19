
import random
import time
from selection_algorithms import randomized_select, deterministic_select

def run_tests():
    sizes = [100, 1000, 5000, 10000]

    for n in sizes:
        arr = [random.randint(1, 100000) for _ in range(n)]
        k = n // 2

        start = time.time()
        randomized_select(arr.copy(), k)
        randomized_time = time.time() - start

        start = time.time()
        deterministic_select(arr.copy(), k)
        deterministic_time = time.time() - start

        print(f"Array size: {n}")
        print(f"Randomized Select Time: {randomized_time:.6f} seconds")
        print(f"Deterministic Select Time: {deterministic_time:.6f} seconds")
        print("-" * 40)


if __name__ == "__main__":
    run_tests()
