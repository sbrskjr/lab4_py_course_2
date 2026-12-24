"""Скрипт для роботи з точками на площині (практична робота №4, варіант 2)."""
import math

import matplotlib.pyplot as plt

from Point_2 import Point_2

POINTS_NUMBER = 4
SHIFT_X = -12.0
FILE_NAME = "output.txt"


def input_points():
    """Вводить координати точок і повертає список об'єктів Point_2."""
    points = []
    print(f"Введіть координати {POINTS_NUMBER} точок (від -100 до 100):")
    for i in range(1, POINTS_NUMBER + 1):
        x = float(input(f"x{i}: "))
        y = float(input(f"y{i}: "))
        points.append(Point_2(x, y))
    return points


def print_points(points):
    """Виводить номери та координати точок на екран."""
    for number, point in enumerate(points, start=1):
        print(f"Точка {number}: ({point.x:.10g}; {point.y:.10g})")


def get_distance(point_a, point_b):
    """Повертає відстань між двома точками."""
    return math.sqrt((point_b.x - point_a.x) ** 2
                     + (point_b.y - point_a.y) ** 2)


def show_points(points, title):
    """Показує точки у графічному вікні matplotlib."""
    x = [point.x for point in points]
    y = [point.y for point in points]
    plt.plot(x, y, "ro")
    # Біля кожної точки підписуємо її номер
    for number, point in enumerate(points, start=1):
        plt.annotate(str(number), (point.x, point.y),
                     xytext=(6, 6), textcoords="offset points")
    # Межі осей однакові в обох вікнах, щоб зсув було добре видно
    plt.xlim(-110, 110)
    plt.ylim(-110, 110)
    plt.title(title)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()


def save_points(points, filename):
    """Записує точки у файл у форматі: (номер) координата_х: координата_у."""
    with open(filename, "w", encoding="utf-8") as file:
        for number, point in enumerate(points, start=1):
            file.write(f"({number}) {point.x:.10g}: {point.y:.10g}\n")


def main():
    """Створює точки, виконує завдання варіанту 2 і зберігає результат."""
    try:
        points = input_points()
    except ValueError:
        print("Помилка: координата має бути числом!")
        return

    print(f"Кількість створених точок: {Point_2.get_count()}")
    print("Координати до змін:")
    print_points(points)
    show_points(points, "Точки до змін")

    # Індекси у списку починаються з нуля: перша точка - 0, четверта - 3
    distance = get_distance(points[0], points[3])
    print(f"Відстань між першою і четвертою точками: {distance:.4f}")

    # Зсув вліво означає зменшення координати x другої точки
    points[1].shift(SHIFT_X, 0.0)
    print("Координати після зсуву другої точки на 12 вліво:")
    print_points(points)
    show_points(points, "Точки після змін")

    try:
        save_points(points, FILE_NAME)
        print(f"Координати збережено у файл {FILE_NAME}")
    except OSError:
        print("Помилка: не вдалося записати файл!")

    # Після очищення списку на точки ніхто не посилається,
    # тому Python викликає деструктор для кожної з них
    points.clear()
    print(f"Кількість точок після видалення: {Point_2.get_count()}")


if __name__ == "__main__":
    main()
