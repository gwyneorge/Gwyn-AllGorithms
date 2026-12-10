'''
Given an array and an integer representing how many positions to shift the array, return the shifted array.
A positive integer shifts the array to the left.
A negative integer shifts the array to the right.
The shift wraps around the array.
'''
def shift_array_v1(arr: list, n: int)->list:
    last_index = len(arr)-1
    x = 0
    while x != n:
        if n > 0:
            element = arr.pop(0)
            arr.insert(last_index,element)
            x+=1
        elif n < 0:
            element = arr.pop(last_index)
            arr.insert(0,element)
            x-=1
    return arr

def shift_array_v2(arr: list, n: int)->list:
    if not arr:
        return arr
    n %= len(arr) # returns a non-negative result for negative n
    return arr[n:] + arr[:n]

def shift_array_v3(arr: list, n: int)->list:
    from collections import deque
    d = deque(arr)
    d.rotate(-n)
    return list(d)
    
print(shift_array([1, 2, 3], 1)) # [2, 3, 1]
print(shift_array([1, 2, 3], -1)) # [3, 1, 2]
print(shift_array(["alpha", "bravo", "charlie"], 5)) # ["charlie", "alpha", "bravo"]
print(shift_array(["alpha", "bravo", "charlie"], -11)) # ["bravo", "charlie", "alpha"]
print(shift_array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 15)) # [5, 6, 7, 8, 9, 0, 1, 2, 3, 4]