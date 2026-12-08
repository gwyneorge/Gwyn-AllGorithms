CONVERSIONS = 0.453592 

def convert_to_kgs(lbs):

    kg = round(lbs * CONVERSIONS,2)

    return f"{lbs} poun{'d' if lbs == 1 else 'ds'} equals {kg:.2f} kilogra{'m' if kg == 1.00 else 'ms'}."

print(convert_to_kgs(1))
# should return "1 pound equals 0.45 kilograms.".
print(convert_to_kgs(0))
# should return "0 pounds equals 0.00 kilograms.".
print(convert_to_kgs(100))
# should return "100 pounds equals 45.36 kilograms.".
print(convert_to_kgs(2.5)) 
# should return "2.5 pounds equals 1.13 kilograms.".
print(convert_to_kgs(2.20462)) 
# should return "2.20462 pounds equals 1.00 kilogram.".