def s(a):
    """Рекурсивная сумма с учётом вложенных списков"""
    sm = 0
    for x in a:
        if isinstance(x, list):
            sm += s(x)
        else:
            sm += x
    return sm
