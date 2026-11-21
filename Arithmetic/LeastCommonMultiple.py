def lcm(a: int, b: int) -> int:
    greater = max(a, b)
    smallest = min(a, b)
    for i in range(greater, a*b+1, greater):
        if i % smallest == 0:
            return i
    return 0

print(lcm(4, 6) == 12 )
print(lcm(9, 6) == 18 )
print(lcm(10, 100) == 100 )
print(lcm(13, 17) == 221 )
print(lcm(45, 70) == 630 )