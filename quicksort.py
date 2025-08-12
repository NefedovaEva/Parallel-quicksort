import random
from concurrent.futures import ThreadPoolExecutor

def parallel_quicksort(collection, comparator, max_depth=2, min_size=100, max_workers=None):
    """
    Многопоточная быстрая сортировка

    - collection: коллекция элементов
    - comparator: функция cmp(a, b). Она возвращает <0, 0 или > 0
    - max_depth: максимальная глубина рекурсии для распараллеливания
    - min_size: минимальный размер сегмента для параллельной сортировки
    - max_workers: число потоков

    Возвращает отсортированный список
    """

    # Определяем число потоков в пуле (по умолчанию – число доступных CPU)
    if max_workers is None:
        try:
            from os import cpu_count
            max_workers = cpu_count() or 1
        except:
            max_workers = 1

    arr = list(collection)
    n = len(arr)

    # Последовательный quicksort
    def _sequential_quicksort(start, end):
        if start >= end:
            return

        pivot_pos = random.randint(start, end)
        pivot_val = arr[pivot_pos]
        arr[pivot_pos], arr[end] = arr[end], arr[pivot_pos]

        i = start
        for j in range(start, end):
            if comparator(arr[j], pivot_val) < 0:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1

        arr[i], arr[end] = arr[end], arr[i]
        _sequential_quicksort(start, i - 1)
        _sequential_quicksort(i + 1, end)

    def _parallel_quicksort(start, end, depth):
        if start >= end:
            return

        # Если кусочек слишком маленький или достигнута глубина распараллеливания, то сортируем последовательно
        if (end - start + 1) <= min_size or depth >= max_depth:
            _sequential_quicksort(start, end)
            return

        pivot_pos = random.randint(start, end)
        pivot_val = arr[pivot_pos]
        arr[pivot_pos], arr[end] = arr[end], arr[pivot_pos]

        i = start
        for j in range(start, end):
            if comparator(arr[j], pivot_val) < 0:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1

        arr[i], arr[end] = arr[end], arr[i]
        p = i

        # Вот здесь можно распараллелить. То есть, когда мы выбрали опорный элемент
        # и переставили элементы относительно опорного элемента, то дальше части коллекции
        # (по обе стороны от него) могут работать независимо в отдельном потоке

        left = executor.submit(_parallel_quicksort, start, p - 1, depth + 1)
        right = executor.submit(_parallel_quicksort, p + 1, end, depth + 1)

        # Нужно дождаться завершения задач
        left.result()
        right.result()

    # Сортировка всего массива
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        _parallel_quicksort(0, n - 1, depth=0)

    return arr

# отладка
# if __name__ == "__main__":
#     data = [9, 3, 3, 1, 2, 8, 2, 7, 9]
#     comparator = lambda a, b: a - b
#     sorted_data = parallel_quicksort(data, comparator, max_workers=4)
#     print(sorted_data)
