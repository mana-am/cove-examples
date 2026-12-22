# multiprocessing and concurrent.futures: share work between several workers. A pool counts the
# primes in four ranges, two processes pass jobs through a queue, four workers add to one shared
# counter under a lock, and a ProcessPoolExecutor checks some numbers.
#
# iOS does not let an app start new processes, so in Cove Python each "process" is a thread in
# the same Python. Code written for multiprocessing runs unchanged, but the workers take turns
# instead of using several CPU cores at once: it is not faster than doing the work in one loop.
import multiprocessing as mp
import time
from concurrent.futures import ProcessPoolExecutor, as_completed


def count_primes(bounds):
    """How many primes are in range(start, stop)."""
    start, stop = bounds
    count = 0
    for n in range(max(start, 2), stop):
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            count += 1
    return count


def cook(name, orders, done):
    """Take orders from the queue until a None arrives, and report each finished dish."""
    while (order := orders.get()) is not None:
        time.sleep(0.05)
        done.put(f"{name} cooked {order}")


def add_up(counter, lock, times):
    for _ in range(times):
        with lock:
            counter.value += 1


def is_perfect(n):
    """A perfect number equals the sum of its divisors (6 = 1 + 2 + 3)."""
    return n, sum(d for d in range(1, n) if n % d == 0) == n


if __name__ == "__main__":
    print(f"{mp.cpu_count()} CPU cores, start method: {mp.get_start_method()}")

    # 1. Pool.map: split a big job into parts, get the results back in order.
    ranges = [(0, 5000), (5000, 10000), (10000, 15000), (15000, 20000)]
    started = time.perf_counter()
    with mp.Pool(4) as pool:
        counts = pool.map(count_primes, ranges)
    for (start, stop), count in zip(ranges, counts):
        print(f"  primes from {start:>5} to {stop:>5}: {count}")
    print(f"Pool: {sum(counts)} primes below 20000 in {time.perf_counter() - started:.2f} s")

    # 2. Process + Queue: two cooks take orders from one queue.
    orders, done = mp.Queue(), mp.Queue()
    cooks = [mp.Process(target=cook, args=(name, orders, done), name=name) for name in ("Ana", "Ben")]
    for worker in cooks:
        worker.start()
    menu = ["soup", "salad", "pasta", "pizza", "cake", "tea"]
    for order in menu:
        orders.put(order)
    for _ in cooks:
        orders.put(None)  # one "stop" for each cook
    for _ in menu:
        print(" ", done.get(timeout=10))
    for worker in cooks:
        worker.join()
    print("Queue: every order cooked, exit codes", [worker.exitcode for worker in cooks])

    # 3. Value + Lock: four workers add to one shared number without losing any additions.
    counter, lock = mp.Value("i", 0), mp.Lock()
    workers = [mp.Process(target=add_up, args=(counter, lock, 1000)) for _ in range(4)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    print(f"Value: the counter reached {counter.value} (4 workers x 1000)")

    # 4. concurrent.futures: results arrive as soon as each one is ready.
    with ProcessPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(is_perfect, n) for n in (6, 28, 100, 496, 500, 8128)]
        perfect = sorted(n for n, yes in (f.result() for f in as_completed(futures)) if yes)
    print("ProcessPoolExecutor: perfect numbers found:", perfect)
