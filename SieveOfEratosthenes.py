"""
Careful Primes Are All Real Numbers Excluding 1.
That Can Only Be Decided By 1 And Them Self's.
So 5 is a prime number.
But 9 is NOT A PRIME NUMBER. because it can be dived by 1,3,9.
"""


def sieve_of_eratosthenes(limit: int) -> list:
    primes = []
    for i in range(2, limit + 1):
        if all(i % n != 0 for n in range(2, i)):
            primes.append(i)
    return primes


def nth_prime(n: int) -> int:
    return sieve_of_eratosthenes(100)[n - 1]


while True:
    number = int(input('Give n: '))
    print(nth_prime(number))