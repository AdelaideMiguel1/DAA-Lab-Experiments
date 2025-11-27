def find_min_max(arr, left, right):
    if left == right:
        return arr[left], arr[left]
    elif right == left + 1:
        return (min(arr[left], arr[right]), max(arr[left], arr[right]))
    else:
        mid = (left + right) // 2
        min1, max1 = find_min_max(arr, left, mid)
        min2, max2 = find_min_max(arr, mid + 1, right)
        return (min(min1, min2), max(max1, max2))

arr = [3, 5, 1, 8, 2, 9]
n = len(arr)
minimum, maximum = find_min_max(arr, 0, n - 1)
print("Minimum:", minimum)
print("Maximum:", maximum)
