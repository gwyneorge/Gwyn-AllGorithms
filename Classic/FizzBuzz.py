def fizz_buzz(n: int)->list:
    array = []

    for i in range(1,n+1):
        if i % 3 == 0 and i % 5 == 0:
            array.append("FizzBuzz")
        elif i % 3 == 0:
            array.append("Fizz")
        elif i % 5 == 0:
            array.append("Buzz")
        else:
            array.append(i)

    return array


print(fizz_buzz(2))
#should return [1, 2].
print(fizz_buzz(4))
# should return [1, 2, "Fizz", 4].
print(fizz_buzz(8))
# should return [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8].
print(fizz_buzz(20))
# should return [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz"].
print(fizz_buzz(50))
# should return [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz", "Fizz", 22, 23, "Fizz", "Buzz", 26, "Fizz", 28, 29, "FizzBuzz", 31, 32, "Fizz", 34, "Buzz", "Fizz", 37, 38, "Fizz", "Buzz", 41, "Fizz", 43, 44, "FizzBuzz", 46, 47, "Fizz", 49, "Buzz"]