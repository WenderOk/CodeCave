def find_kth_order_statistic(A, k):
    # if k < 1 or k > len(A):
    #     return A[0]

    min_val = min(A)
    max_val = max(A)
    range_size = max_val - min_val + 1

    count = [0] * range_size
    for num in A:
        count[num - min_val] += 1

    elements_seen = 0
    for i in range(range_size):
        elements_seen += count[i]
        if elements_seen >= k:
            return i + min_val

    data = [12, -5, 7, 0, -5, 3, 12, 8]
    k = 4

    result = find_kth_order_statistic(data, k)
    
    print(result)