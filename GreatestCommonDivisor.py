def gcd_v1(x:int, y:int)->int:
    biggest_number = x if x > y else y
    number = 1
    for i in range(2,biggest_number+1):
        if x % i == 0 and y % i == 0:
            number = i
    return number

def gcd(x:int, y:int)->int:
    biggest_number = x if x > y else y
    number = 1
    for i in range(2,biggest_number+1):
        if x % i == 0 and y % i == 0:
            number = i
    return number

print(gcd(4, 6)) # 2
print(gcd(20, 15)) # 5
print(gcd(13, 17)) # 1
print(gcd(654, 456)) # 6
print(gcd(3456, 4320)) # 864