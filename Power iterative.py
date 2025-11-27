def power_iterative(a, b):
    result = 1
    for _ in range(b):
        result *= a
    return result


print(power_iterative(2, 5))  