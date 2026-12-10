"""
Given an array of recipe ingredients and a number to scale the recipe, return an array with the quantities scaled accordingly.

    Each item in the given array will be a string in the format: "quantity unit ingredient". For example "2 C Flour".
    Scale the quantity by the given number. Do not include any trailing zeros and do not convert any units.
    Return the scaled items in the same order they are given.
"""

import re

def format_number(value: float) -> str:
    if value.is_integer():
        return str(int(value))
    return f"{value:.2f}".rstrip("0").rstrip(".")

def scale_recipe(ingredients: list, scale: float|int)-> list:
    scaled = []
    for ingredient in ingredients:
        match = re.match(r"\d+(?:\.\d+)?", ingredient)
        if not match:
            scaled.append(ingredient)
            continue

        measurement = match.group(0)
        new_amount = format_number(float(measurement) * scale)
        updated = ingredient[: match.start(0)] + new_amount + ingredient[match.end(0):]
        scaled.append(updated)
    return scaled

print(scale_recipe(["2 C Flour", "1.5 T Sugar"], 2))
#should return ["4 C Flour", "3 T Sugar"].
print(scale_recipe(["4 T Flour", "1 C Milk", "2 T Oil"], 1.5))
#should return ["6 T Flour", "1.5 C Milk", "3 T Oil"].
print(scale_recipe(["3 C Milk", "2 C Oats"], 0.5))
#should return ["1.5 C Milk", "1 C Oats"].
print(scale_recipe(["2 C All-purpose Flour", "1 t Baking Soda", "1 t Salt", "1 C Butter", "0.5 C Sugar", "0.5 C Brown Sugar", "1 t Vanilla Extract", "2 C Chocolate Chips"], 2.5))
#should return ["5 C All-purpose Flour", "2.5 t Baking Soda", "2.5 t Salt", "2.5 C Butter", "1.25 C Sugar", "1.25 C Brown Sugar", "2.5 t Vanilla Extract", "5 C Chocolate Chips"].