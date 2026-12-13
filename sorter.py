# Creates a key used for the quicksort, can be placed with a custom algorithm for other keys
def sort_key(item):
    # Higher count first, ties break alphabetically by label
    return (-item[1]["count"], str(item[0]).lower())

# Pythons built in sorted() method using timsort would be more efficient, O(n log n) and is run in C
# But i need a custom sort algorithm
def quicksort(items, key=sort_key):
    # ITEM structure: (label(e.g. FAILED), {stats dict})
    
    # len 0 or 1, already sorted
    if len(items) <= 1:
        return list(items)

    # Pick middle element as pivot
    pivot = items[len(items) // 2]
    pivot_key = key(pivot)

    # All items < pivot
    left = [item for item in items if key(item) < pivot_key]
    # All items = to pivot
    middle = [item for item in items if key(item) == pivot_key]
    # All items > pivot
    right = [item for item in items if key(item) > pivot_key]

    # Recursive calls until each list contains only 1 item, then gets reconstructed sorted
    return quicksort(left, key) + middle + quicksort(right, key)