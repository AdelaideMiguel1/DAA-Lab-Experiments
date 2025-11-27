def divide_and_conquer_sum(arr, left, right):
    if left == right:
        return arr[left]
    mid = (left + right) // 2
    left_sum = divide_and_conquer_sum(arr, left, mid)
    right_sum = divide_and_conquer_sum(arr, mid + 1, right)
    return left_sum + right_sum

arr = [1, 2, 3, 4, 5]
n = len(arr)
result = divide_and_conquer_sum(arr, 0, n - 1)
print(result)
