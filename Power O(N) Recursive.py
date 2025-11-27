# -*- coding: utf-8 -*-
"""
Power recursive
"""

"""def power(base, exponent):
    if(exponent==0)
       return 1
   else:
       return base*power(base, exponent-1)

"""


"""Factorial of nnumbers"""

def factorial(n):
    if n == 0 or n == 1:
        return 1  
    
    
    else:
        return n * factorial(n - 1)  
    
num = int(input("Enter a number: "))
print("Factorial of", num, "is", factorial(num))


"""sum of n numbers
def sum(n):
    if(n==0):
        return 0
    else:
        return n+sum(n-1)
    n=5
    res=sum( n)
    print (sum, 'res')
    
    """
    
    
