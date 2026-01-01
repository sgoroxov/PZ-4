import logging as lg
import time

from fib import f_it, f_rec, f_rec_f
from sum_lst import s


lg.basicConfig(level=lg.INFO, format="%(message)s")

n = 50

lg.info(f"\n=== Задача 1 — Числа Фибоначчи (n = {n}) ===")

# --- Итеративная ---
t1 = time.perf_counter()
r1 = f_it(n)
t2 = time.perf_counter()
lg.info(f"iterative fib({n}) = {r1}, time = {t2 - t1:.6f} s")

# # --- Рекурсивная медленная ---
# t3 = time.perf_counter()
# r2 = f_rec(n)
# t4 = time.perf_counter()
# lg.info(f"recursive slow fib({n}) = {r2}, time = {t4 - t3:.6f} s")

lg.info("\n=== Задача 2 — Рекурсивная сумма вложенных списков ===")

lst = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]

lg.info(f"list = {lst}")
lg.info(f"sum  = {s(lst)}")
