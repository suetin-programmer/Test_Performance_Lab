import sys
from fractions import Fraction

def get_data(path: str)-> list[tuple[Fraction, ...]]:
    with open(path, "r", encoding="utf-8") as file:
        pairs = [tuple(Fraction(s) for s in line.split()) for line in file if line.strip()]
    return pairs

def dot_is_circle(circle: list[tuple[Fraction,...]], dots: list[tuple[Fraction, ...]])->list[int]:
    """
    Проверяет принадлежит ли точка эллипсу, формирует список со значениями
    0 - лежит на окружности, 1 - принадлежит, 2 - не принадлежит
    :param circle: координаты центра эллипса и значение полуосей
    :param dots: координаты точек
    :return: list
    """
    x_o, y_o = circle[0]
    x_a, y_b = circle[1]
    a = abs(x_a - x_o)
    b = abs(y_b - y_o)
    if a == 0 or b == 0:
        raise ValueError("Вырожденный эллипс")
    arr = list()
    for x, y in dots:
        term = ((x - x_o) ** 2/(a ** 2) + (y - y_o) ** 2/(b ** 2))
        if term == 1:
            arr.append(0)
        elif term < 1:
            arr.append(1)
        else:
            arr.append(2)
    return arr

def main()-> None:
    args = sys.argv[1:]
    if args:
        path_circle, path_dots = args
    else:
        path_circle, path_dots = input().split(' ')

    circle = get_data(path_circle)
    dots = get_data(path_dots)

    arr = dot_is_circle(circle, dots)
    print(*arr, sep = "\n")

if __name__ == "__main__":
    main()