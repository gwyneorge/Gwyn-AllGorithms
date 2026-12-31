import re
def string_sum(s):
    numbers = [int(n) for n in re.findall(r"\d+", s)]
    return sum(numbers)

print(string_sum("3apples2bananas"))
# should return 5.
print(string_sum("10cats5dogs2birds"))
# should return 17.
print(string_sum("125344"))
# should return 125344.
print(string_sum("a1b20c300"))
# should return 321.
print(string_sum("a12b34c56d78e90f123g456h789i0j1k2l3m4n5"))
# should return 1653.