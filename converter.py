"""Функции перевода температуры между шкалами Цельсия, Фаренгейта и Кельвина."""

ABSOLUTE_ZERO_C = -273.15


def c_to_f(c):
    return c * 9 / 5 + 32


def f_to_c(f):
    return (f - 32) * 5 / 9


def c_to_k(c):
    if c < ABSOLUTE_ZERO_C:
        raise ValueError("Температура ниже абсолютного нуля")
    return c - ABSOLUTE_ZERO_C


def k_to_c(k):
    if k < 0:
        raise ValueError("Температура в кельвинах не может быть отрицательной")
    return k + ABSOLUTE_ZERO_C
