"""Консольный конвертер температур."""

from converter import c_to_f, f_to_c, c_to_k, k_to_c

MENU = """
1 - Цельсий -> Фаренгейт
2 - Фаренгейт -> Цельсий
3 - Цельсий -> Кельвин
4 - Кельвин -> Цельсий
0 - Выход"""

ACTIONS = {
    "1": (c_to_f, "°C", "°F"),
    "2": (f_to_c, "°F", "°C"),
    "3": (c_to_k, "°C", "K"),
    "4": (k_to_c, "K", "°C"),
}


def main():
    while True:
        print(MENU)
        choice = input("Выберите действие: ").strip()
        if choice == "0":
            break
        if choice not in ACTIONS:
            print("Нет такого пункта")
            continue
        func, src, dst = ACTIONS[choice]
        try:
            value = float(input(f"Введите значение ({src}): "))
            print(f"{value} {src} = {func(value):.2f} {dst}")
        except ValueError as e:
            print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()
