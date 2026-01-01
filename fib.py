import logging as lg
import time


def fib_it(n):
    """Итеративная функция Фибоначчи"""
    a, b = 0, 1
    for _ in range(n):
            a, b = b, a + b
    return a


# кэш для оптимизированной рекурсии
_cache = {0: 0, 1: 1}

def fib_rec(n):
    """Рекурсивная функция с мемоизацией"""
    if n in _cache:
        return _cache[n]
    _cache[n] = fib_rec(n - 1) + fib_rec(n - 2)
    return _cache[n]
