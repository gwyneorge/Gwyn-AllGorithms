import datetime as dt

def calculate_age(birthday: str)->int:
    check = dt.datetime.strptime('2025-11-27','%Y-%m-%d')
    birthday = dt.datetime.strptime(birthday,'%Y-%m-%d')

    if birthday > check:
        years = 0
    else:
        years = ( check.year - birthday.year - ((check.month, check.day) < (birthday.month, birthday.day)))

    return years

print(calculate_age("2026-11-20"))
# should return 0.
print(calculate_age("2000-11-20"))
# should return 25.
print(calculate_age("2000-12-01"))
# should return 24.
print(calculate_age("2014-10-25"))
# should return 11.
print(calculate_age("1994-01-06"))
# should return 31.
print(calculate_age("1994-12-14"))
# should return 30.

"""
Given the date of someone's birthday in the format YYYY-MM-DD,
return the person's age as of November 27th, 2025.

Assume all birthdays are valid dates before November 27th, 2025.
Return the age as an integer.
Be sure to account for whether the person has already had their birthday in 2025.
"""