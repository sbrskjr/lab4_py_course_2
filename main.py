import math
import matplotlib.pyplot as plt
from Point_2 import Point_2


def input_points():
    points = []
    print("Введіть координати 4 точок (від -100 до 100):")
    for i in range(4):
        x = float(input(f"x{i + 1}: "))
        y = float(input(f"y{i + 1}: "))
        points.append(Point_2(x, y))
    return points


def print_points(points):
    for i in range(len(points)):
        print(f"Точка {i + 1}: ({points[i].x}; {points[i].y})")


def get_distance(a, b):
    return math.sqrt((b.x - a.x) ** 2 + (b.y - a.y) ** 2)


def show_points(points, title):
    x = []
    y = []
    for i in range(len(points)):
        x.append(points[i].x)
        y.append(points[i].y)
        plt.text(points[i].x + 3, points[i].y + 3, str(i + 1))
    plt.plot(x, y, "ro")
    # однакові межі, щоб на двох графіках було видно зсув
    plt.xlim(-110, 110)
    plt.ylim(-110, 110)
    plt.title(title)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid()
    plt.show()


def save_points(points, filename):
    with open(filename, "w") as file:
        for i in range(len(points)):
            file.write(f"({i + 1}) {points[i].x}: {points[i].y}\n")


def main():
    try:
        points = input_points()
    except ValueError:
        print("Помилка: координата має бути числом!")
        return

    print("Кількість створених точок:", Point_2.get_count())
    print("Координати до змін:")
    print_points(points)
    show_points(points, "Точки до змін")

    distance = get_distance(points[0], points[3])
    print("Відстань між першою і четвертою точками:", distance)

    points[1].shift(-12, 0)
    print("Координати після зсуву другої точки на 12 вліво:")
    print_points(points)
    show_points(points, "Точки після змін")

    try:
        save_points(points, "output.txt")
        print("Координати збережено у файл output.txt")
    except OSError:
        print("Помилка: не вдалося записати файл!")

    # список порожній, тому для кожної точки викликається __del__
    points.clear()
    print("Кількість точок після видалення:", Point_2.get_count())


if __name__ == "__main__":
    main()
