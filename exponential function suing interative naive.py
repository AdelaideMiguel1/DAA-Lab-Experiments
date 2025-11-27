'''def power_iterative(x, n):
 result = 1
 for _ in range(n):
   result *= x
 return result
x = 2
n = 10
print("Naive Iterative (O(n)):", power_iterative(x, n))
'''

'''def power_divide_n(x, n):
 if n == 0:
   return 1
 return x * power_divide_n(x, n - 1)
x = 2
n = 10
print("Divide & Conquer O(n):", power_divide_n(x, n))
'''

def power_divide_log(x, n):
 if n == 0:
  return 1
 elif n % 2 == 0:
    half = power_divide_log(x, n // 2)
    return half * half
 else:
     half = power_divide_log(x, n // 2)
     return x * half * half
x = 2
n = 10
print("Divide & Conquer O(log n):", power_divide_log(x, n))