import logging as lg
import time


def f_it(n):
    """Итеративная функция Фибоначчи"""
    a, b = 0, 1
    for _ in range(n):
            a, b = b, a + b
    return a


def f_rec(n):
    """Рекурсивная (медленная) функция Фибоначчи"""
    if n <= 1:
        return n
    return f_rec(n - 1) + f_rec(n - 2)


# кэш для оптимизированной рекурсии
_cache = {0: 0, 1: 1}

def f_rec_f(n):
    """Рекурсивная функция с мемоизацией"""
    if n in _cache:
        return _cache[n]
    _cache[n] = f_rec_f(n - 1) + f_rec_f(n - 2)
    return _cache[n]
