GALLON_TO_LITERS = 3.78541
def fuel_to_add(current_gallons, required_liters):

    current_litters = current_gallons * GALLON_TO_LITERS
    print(f"current_litters: {current_litters}")

    return 0 if current_litters > required_liters else round((required_liters - current_litters) // GALLON_TO_LITERS + 1) # to not import ceil

print(fuel_to_add(0, 1))
# should return 1.
print(fuel_to_add(5, 40))
# should return 6.
print(fuel_to_add(10, 30))
# should return 0.
print(fuel_to_add(896, 20500))
# should return 4520.
print(fuel_to_add(1000, 50000))
# should return 12209.