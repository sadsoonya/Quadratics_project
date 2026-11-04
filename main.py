"""Документированная версия программы Quadratics.

Решает квадратное уравнение ax² + bx + c = 0 и строит график функции.
"""

import math
import numpy as np
import matplotlib.pyplot as plt


def solve_quadratic(a, b, c):
    """Возвращает дискриминант и список действительных корней."""
    # Проверяем, что уравнение является квадратным.
    if a == 0:
        raise ValueError("Коэффициент a не должен быть равен нулю.")

    # Вычисляем дискриминант.
    discriminant = b ** 2 - 4 * a * c

    # Положительный дискриминант означает наличие двух корней.
    if discriminant > 0:
        x1 = (-b + math.sqrt(discriminant)) / (2 * a)
        x2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return discriminant, [x1, x2]

    # Нулевой дискриминант означает наличие одного корня.
    if discriminant == 0:
        return discriminant, [-b / (2 * a)]

    # Отрицательный дискриминант: действительных корней нет.
    return discriminant, []


def plot_parabola(a, b, c, roots):
    """Строит параболу и отмечает найденные действительные корни."""
    # Выбираем диапазон x вокруг вершины параболы.
    vertex_x = -b / (2 * a)
    x = np.linspace(vertex_x - 10, vertex_x + 10, 400)
    y = a * x ** 2 + b * x + c

    # Создаём график и отображаем функцию.
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, label=f"y = {a}x² + {b}x + {c}")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.grid(True)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("График квадратной функции")

    # Добавляем на график точки пересечения с осью X.
    for root in roots:
        plt.scatter(root, 0, color="red", label=f"Корень: {root:.2f}")

    plt.legend()
    plt.show()


def main():
    """Организует ввод коэффициентов, вычисления и вывод результата."""
    print("Решение квадратного уравнения ax² + bx + c = 0")

    try:
        # Считываем коэффициенты уравнения.
        a = float(input("Введите коэффициент a: "))
        b = float(input("Введите коэффициент b: "))
        c = float(input("Введите коэффициент c: "))

        # Вычисляем дискриминант и корни.
        discriminant, roots = solve_quadratic(a, b, c)
        print(f"Дискриминант: {discriminant}")

        # Выводим результат в зависимости от числа корней.
        if len(roots) == 2:
            print(f"Два корня: x1 = {roots[0]}, x2 = {roots[1]}")
        elif len(roots) == 1:
            print(f"Один корень: x = {roots[0]}")
        else:
            print("Действительных корней нет.")

        # После вычислений строим график функции.
        plot_parabola(a, b, c, roots)

    except ValueError as error:
        # Обрабатываем ошибку ввода или недопустимое значение a.
        print(f"Ошибка: {error}")


# Запускаем главную функцию при запуске файла напрямую.
if __name__ == "__main__":
    main()
