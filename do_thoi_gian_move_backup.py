"""Do thoi gian move_all_to_backup (ms), chay: python do_thoi_gian_move_backup.py"""
from collections import deque
from timeit import timeit


def ai_pop_zero(items):
    queue = list(items)
    moved = []
    while queue:
        moved.append(queue.pop(0))
    return moved


def fixed_deque(items):
    queue = deque(items)
    moved = list(queue)
    queue.clear()
    return moved


print("n | AI (ms) | sua (ms)")
for n in (25_000, 50_000, 100_000):
    data = range(n)
    repeats = 3
    old = timeit(lambda: ai_pop_zero(data), number=repeats) * 1000 / repeats
    new = timeit(lambda: fixed_deque(data), number=repeats) * 1000 / repeats
    print(f"{n:,} | {old:.3f} | {new:.3f}")
