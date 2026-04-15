import time
import random


# 1. Класс Queue
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        if not self.is_empty():
            return self.items[0]
        return None


# 2. Моделирование обработки задач в очереди
def process_tasks(task_times):
    q = Queue()
    for t in task_times:
        q.enqueue(t)

    current_time = 0
    print("Процесс обработки задач:")
    while not q.is_empty():
        task_time = q.dequeue()
        current_time += task_time
        print(f"  Задача завершена в момент времени: {current_time}")


# 3. Сортировка слиянием (MergeSort)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# 4. Пузырьковая сортировка (BubbleSort)
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# --- Демонстрация работы ---

# Демонстрация очереди
print("=== Демонстрация работы очереди ===")
task_times = [3, 2, 5, 1]
process_tasks(task_times)
print()

# Демонстрация MergeSort
print("=== Демонстрация MergeSort ===")
arr = [38, 27, 43, 3, 9, 82, 10]
sorted_arr = merge_sort(arr)
print(f"Исходный массив: {arr}")
print(f"Отсортированный массив: {sorted_arr}")
print()

# Анализ времени выполнения сортировок
print("=== Анализ времени выполнения сортировок ===")
sizes = [10, 100, 1000]
for size in sizes:
    arr = [random.randint(0, 1000) for _ in range(size)]

    # Измеряем время MergeSort
    start = time.time()
    merge_sort(arr.copy())
    merge_time = time.time() - start

    # Измеряем время BubbleSort
    start = time.time()
    bubble_sort(arr.copy())
    bubble_time = time.time() - start

    print(f"Размер списка: {size}")
    print(f"  Время MergeSort: {merge_time:.6f} сек")
    print(f"  Время BubbleSort: {bubble_time:.6f} сек")