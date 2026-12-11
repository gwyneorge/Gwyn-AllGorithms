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

print(int_to_roman(18))
# should return "XVIII".
print(int_to_roman(19))
# should return "XIX".
print(int_to_roman(1464))
# should return "MCDLXIV".
print(int_to_roman(2025))
# should return "MMXXV".
print(int_to_roman(3999))
# should return "MMMCMXCIX".
print(int_to_roman(1994))
# should return "MCMXCIV".