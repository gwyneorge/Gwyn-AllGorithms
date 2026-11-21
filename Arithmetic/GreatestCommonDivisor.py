def gcd_v1(x:int, y:int)->int:
    biggest_number = x if x > y else y
    number = 1
    for i in range(2,biggest_number+1):
        if x % i == 0 and y % i == 0:
            number = i
    return number

def gcd_v2(x:int, y:int)->int:
    for i in range(min(x, y), 0, -1):
        if x % i == 0 and y % i == 0:
            return i
    return 1

print(gcd(4, 6) == 2) # 2
print(gcd(20, 15) == 5) # 5
print(gcd(13, 17) == 1) # 1
print(gcd(654, 456) == 6) # 6
print(gcd(3456, 4320) == 864) # 864