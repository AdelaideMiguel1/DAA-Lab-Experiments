def power_linear(a, b):
    if b == 0:
        return 1
    return a * power_linear(a, b - 1)

print(power_linear(2, 5)) 