import argparse
import sys

import numpy as np

def read_file(path)->list[int]:
    with open(path, "r", encoding = "utf-8") as file:
        nums = [int(line) for line in file if line.strip()]
    return nums

def get_median(nums: list[int])->int:
    """
    Преобразует список в массив numpy для ускорения вычислений при большом n.
    Медиана ищется numpy.median() - выполняется за линейное время т.к. используется алгоритм медианы медиан, что
    быстрее чем сортировка питона (n log n)+ выбор медианы
    :param nums: список целых чисел
    :return: медиана
    """
    nums_np = np.array(nums)
    return int(np.median(nums_np, overwrite_input = True))

def get_count_step(nums: list[int], target: int)-> int:
    return sum(abs(target - i) for i in nums)

def print_res(count_step:int)->None:
    if count_step <= 20:
        print(count_step)
    else:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")


def main()-> None:
    args = sys.argv[1:]
    if args:
        path_nums = args[0]
    else:
        path_nums = input()
    nums = read_file(path_nums)
    median = get_median(nums)
    count_step = get_count_step(nums, median)
    print_res(count_step)

if __name__ == "__main__":
    main()