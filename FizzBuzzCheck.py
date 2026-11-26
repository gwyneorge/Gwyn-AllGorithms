def is_fizz_buzz(sequence: list)->bool:
    for index, element in enumerate(sequence, start=1):
        if index % 15 == 0:
            expected = "FizzBuzz"
        elif index % 3 == 0:
            expected = "Fizz"
        elif index % 5 == 0:
            expected = "Buzz"
        else:
            expected = index

        if element != expected:
            return False
    return True


print(is_fizz_buzz([1, 2, "Fizz", 4]))
#should return True.
print(is_fizz_buzz([1, 2, 3, 4]))
#should return False.
print(is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", 7]))
#should return False.
print(is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "FizzBuzz"]))
#should return False.
print(is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "Fizz"]))
#should return False.
print(is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "Buzz"]))
#should return False.
print(is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz", "Fizz", 22, 23, "Fizz", "Buzz", 26, "Fizz", 28, 29, "FizzBuzz", 31, 32, "Fizz", 34, "Buzz", "Fizz", 37, 38, "Fizz", "Buzz", 41, "Fizz", 43, 44, "FizzBuzz", 46, 47, "Fizz", 49, "Buzz"]))
#should return True.