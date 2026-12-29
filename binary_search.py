
# Binary Search Iteratif
def binary_search_iteratif(data, target):
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = (low + high) // 2

        if data[mid] == target:
            return mid

        elif data[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Binary Search Rekursif
def binary_search_rekursif(data, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if data[mid] == target:
        return mid

    elif data[mid] < target:
        return binary_search_rekursif(
            data, target, mid + 1, high
        )

    else:
        return binary_search_rekursif(
            data, target, low, mid - 1
        )
