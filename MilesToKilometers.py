MILE_IN_KILOMETERS = 1.60934
def convert_to_km(miles):

    kilometers = miles * MILE_IN_KILOMETERS
    return round(kilometers) if round(kilometers,2).is_integer() else round(kilometers,2)

print(convert_to_km(1))
# should return 1.61.
print(convert_to_km(21))
# should return 33.8.
print(convert_to_km(3.5))
# should return 5.63.
print(convert_to_km(0))
# should return 0.
print(convert_to_km(0.621371))
# should return 1.
