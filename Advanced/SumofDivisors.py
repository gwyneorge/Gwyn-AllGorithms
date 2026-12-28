"""
implemented the sigma function from https://www.youtube.com/watch?v=6Yl8-61B__Y
"""

def sum_divisors(n):
    total = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            total += i
            if i != n // i:  # don't count a square root twice
                total += n // i
        i += 1
    return total

print(sum_divisors(6))
# should return 12.
print(sum_divisors(13))
# should return 14.
print(sum_divisors(28))
# should return 56.
print(sum_divisors(84))
# should return 224.
print(sum_divisors(549))
# should return 806.
print(sum_divisors(9348))
# should return 23520.
