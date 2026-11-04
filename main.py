import math
import numpy as np
import matplotlib.pyplot as plt


def solve_quadratic(a, b, c):
    """Вычисляет дискриминант и действительные корни уравнения."""
    if a == 0:
        raise ValueError("Коэффициент a не должен быть равен нулю.")
    d = b ** 2 - 4 * a * c
    if d > 0:
        return d, [(-b + math.sqrt(d)) / (2 * a),
                   (-b - math.sqrt(d)) / (2 * a)]
    if d == 0:
        return d, [-b / (2 * a)]
    return d, []


def plot_parabola(a, b, c, roots):
    """Строит график квадратной функции и отмечает её корни."""
    vertex_x = -b / (2 * a)
    x = np.linspace(vertex_x - 10, vertex_x + 10, 400)
    y = a * x ** 2 + b * x + c

    plt.figure(figsize=(8, 5))
    plt.plot(x, y, label=f"y = {a}x² + {b}x + {c}")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.grid(True)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("График квадратной функции")
    for root in roots:
        plt.scatter(root, 0, color="red", label=f"Корень: {root:.2f}")
    plt.legend()
    plt.show()


def main():
    """Запрашивает коэффициенты, решает уравнение и строит график."""
    print("Решение квадратного уравнения ax² + bx + c = 0")
    try:
        a = float(input("Введите коэффициент a: "))
        b = float(input("Введите коэффициент b: "))
        c = float(input("Введите коэффициент c: "))
        d, roots = solve_quadratic(a, b, c)
        print(f"Дискриминант: {d}")
        if len(roots) == 2:
            print(f"Два корня: x1 = {roots[0]}, x2 = {roots[1]}")
        elif len(roots) == 1:
            print(f"Один корень: x = {roots[0]}")
        else:
            print("Действительных корней нет.")
        plot_parabola(a, b, c, roots)
    except ValueError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
