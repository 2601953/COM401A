def sort_key(item):
    # Higher count first, ties break alphabetically by label
    return (-item[1]["count"], str(item[0]).lower())

def quicksort(items, key=sort_key):
    if len(items) <= 1:
        return list(items)

    pivot = items[len(items) // 2]
    pivot_key = key(pivot)

    left = [item for item in items if key(item) < pivot_key]
    middle = [item for item in items if key(item) == pivot_key]
    right = [item for item in items if key(item) > pivot_key]

    return quicksort(left, key) + middle + quicksort(right, key)