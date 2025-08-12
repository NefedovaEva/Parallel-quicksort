import random
from quicksort import parallel_quicksort


def test_sort_basic():
    data = [5, 3, 8, 1, 2, 9, 4, 5]
    comparator = lambda a, b: a - b
    sorted_data = parallel_quicksort(data, comparator, max_workers=4)
    assert sorted_data == sorted(data)


def test_sort_empty():
    data = []
    comparator = lambda a, b: a - b
    sorted_data = parallel_quicksort(data, comparator, max_workers=4)
    assert sorted_data == []


def test_sort_reverse():
    data = list(range(10000, 0, -1))
    comparator = lambda a, b: a - b
    sorted_data = parallel_quicksort(data, comparator, max_workers=4)
    assert sorted_data == sorted(data)


def test_sort_large():
    random.seed(42)
    data = [random.randint(-1000000, 1000000) for _ in range(10000)]
    comparator = lambda a, b: a - b
    sorted_data = parallel_quicksort(data, comparator, max_workers=4)
    assert sorted_data == sorted(data)


if __name__ == "__main__":
    test_sort_basic()
    test_sort_empty()
    test_sort_reverse()
    test_sort_large()
    print("ОК")