import sys
from multiprocessing import Pool

def get_path(n: int, m: int)-> list[int]:
    path = list()
    cur = 0

    while True:
        path.append(cur + 1)
        cur = (cur + m - 1) % n

        if cur == 0:
            break

    return path

def main()-> None:
    """
    Функция выводит в консоль объединенные пути
    p.s не совсем понял, что значит, что программа должна обрабатывать 2 массива одновременно,
    поэтому я выбрал реальную параллельность, потоки в питоне это имитация параллельности, поскольку gil все равно один,
    а каждый процесс имеет свой личный gil, поэтому в таком случае задачи реально выполняются параллельно
    :return:
    """
    args = sys.argv[1:]
    try:
        if args:
            n1, m1, n2, m2 = map(int, args)
        else:
            n1, m1, n2, m2 = map(int, input().split())
    except ValueError:
        sys.exit("Нужно 4 целых числа")

    with Pool(processes = 2) as pool:
        path1, path2 = pool.starmap(get_path, [(n1, m1), (n2, m2)])

    print("".join(map(str, path1 + path2)))

if __name__ == "__main__":
    main()