"""
Disclaimer... Constraints: 1 <= num <= 3999
above 3999 roman used special characters
which are the integers 1-3999 with a line over them called vinculum
They are not supported by standart utf-8 so they are never asked
"""

roman_to_int_ones_map = {
    0:'',
    1:'I',
    2:'II',
    3:'III',
    4:'IV',
    5:'V',
    6:'VI',
    7:'VII',
    8:'VIII',
    9:'IX',
}
roman_to_int_tens_map = {
    0:'',
    1:'X',
    2:'XX',
    3:'XXX',
    4:'XL',
    5:'L',
    6:'LX',
    7:'LXX',
    8:'LXXX',
    9:'XC',
}
roman_to_int_hundreds_map = {
    0:'',
    1:'C',
    2:'CC',
    3:'CCC',
    4:'CD',
    5:'D',
    6:'DC',
    7:'DCC',
    8:'DCCC',
    9:'CM',
}
roman_to_int_thousants_map = {
    0:'',
    1:'M',
    2:'MM',
    3:'MMM',
    4:'Mv',
    5:'v',
    6:'vM',
    7:'vMM',
    8:'vMMM',
    9:'Mx',
}


def int_to_roman(s):

    thousants = roman_to_int_thousants_map.get(s // 1000)
    hundreds = roman_to_int_hundreds_map.get(s % 1000 // 100)
    tens = roman_to_int_tens_map.get(s % 1000 % 100 // 10)
    ones = roman_to_int_ones_map.get(s % 1000 % 100 % 10)

    roman_number = thousants+hundreds+tens+ones

    return roman_number

# V2 build digitis
def build_digit(d: int, one: str, five: str, ten: str) -> str:
  if d == 0:
    return ""
  if d < 4:
    return one * d
  if d == 4:
    return one + five
  if d < 9:
    return five + one * (d - 5)
  return one + ten

def int_to_roman_extended(num: int) -> str:
  places = [
    (1000, "M", "v", "x"),
    (100, "C", "D", "M"),
    (10, "X", "L", "C"),
    (1, "I", "V", "X"),
  ]

  parts = []
  remainder = num
  for base, one, five, ten in places:
    digit, remainder = divmod(remainder, base)
    parts.append(build_digit(digit, one, five, ten))

  return "".join(parts)

# print(int_to_roman(18))
# # should return "XVIII".
# print(int_to_roman(19))
# # should return "XIX".
# print(int_to_roman(1464))
# # should return "MCDLXIV".
# print(int_to_roman(2025))
# # should return "MMXXV".
# print(int_to_roman(3999))
# # should return "MMMCMXCIX".
# print(int_to_roman(1994))
# # should return "MCMXCIV".

print((4%5))