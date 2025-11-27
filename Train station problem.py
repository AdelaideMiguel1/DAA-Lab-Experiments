
def is_possible(arrival, departure):
    stack = []
    j = 0
    n = len(arrival)
    for i in range(n):
        stack.append(arrival[i])
       
        while stack and stack[-1] == departure[j]:
            stack.pop()
            j += 1
    return not stack


arrival = [1, 2, 3, 4, 5]
departure = [4, 5, 3, 2, 1]
if is_possible(arrival, departure):
    print("Yes, the departure sequence is possible.")
else:
    print("No, the departure sequence is not  possible.")