def get_kth_small(arr, k):
    # Вспомогательная функция без сортировки для маленьких списков (до 5 элементов)
    temp = arr.copy()
    for _ in range(k - 1):
        temp.remove(min(temp))
    return min(temp)

def quickSelect(A, k):
    if not A or k < 1 or k > len(A):
        return None

    # Базовый случай без сортировки
    if len(A) <= 5:
        return get_kth_small(A, k)

    # Разбиваем на группы по 5 и ищем медиану каждой группы без сортировки
    chunks = [A[i:i + 5] for i in range(0, len(A), 5)]
    medians = [get_kth_small(chunk, len(chunk) // 2 + 1) for chunk in chunks]

    pivot = quickSelect(medians, (len(medians) + 1) // 2)

    left = [a for a in A if a < pivot]
    mid = [a for a in A if a == pivot]
    right = [a for a in A if a > pivot]

    if k <= len(left):
        return quickSelect(left, k)
    if k <= len(left) + len(mid):
        return pivot
    return quickSelect(right, k - len(left) - len(mid))

print(quickSelect([-1, 4, 7, 8, 1, 100, 5, 2, 3], 3))
