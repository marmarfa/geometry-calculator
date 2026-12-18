def sliding_sum(lst, k):
    """Return sums of all consecutive windows of length k."""
    if k <= 0:
        raise ValueError("Размер окна должен быть положительным")

    if k > len(lst):
        return []

    result = []
    current_sum = sum(lst[:k])
    result.append(current_sum)

    for index in range(k, len(lst)):
        current_sum += lst[index] - lst[index - k]
        result.append(current_sum)

    return result
