"""Простые проверки функций конвертера. Запуск: python test_converter.py"""

from converter import c_to_f, f_to_c, c_to_k, k_to_c

assert c_to_f(0) == 32
assert c_to_f(100) == 212
assert f_to_c(212) == 100
assert c_to_k(0) == 273.15
assert k_to_c(0) == -273.15

try:
    c_to_k(-300)
    raise AssertionError("ожидалась ошибка")
except ValueError:
    pass

print("Все тесты пройдены")
