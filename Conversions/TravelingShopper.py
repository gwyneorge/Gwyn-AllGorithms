RATES = {
    "USD": 1.00,
    "EUR": 1.10,
    "GBP": 1.25,
    "JPY": 0.0070,
    "CAD": 0.75,
}

def buy_items(funds, items):
    can_buy_count = 0
    user_funds = float(funds[0]) * RATES[funds[1]]
    
    for item in items:
        price = float(item[0]) * RATES[item[1]]
        if price > user_funds:
            break
        else:
            can_buy_count += 1
            user_funds=user_funds-price

    if can_buy_count == 0:
        return_msg = "Innofisicient founds"
    elif can_buy_count == len(items):
        return_msg = "Buy them all!"
    else:
        return_msg = f"Buy the first {can_buy_count} items."

    return return_msg

print(buy_items(["150.00", "USD"], [["50.00", "USD"], ["75.00", "USD"], ["30.00", "USD"]]))
#  should return "Buy the first 2 items.".
print(buy_items(["200.00", "EUR"], [["50.00", "USD"], ["50.00", "USD"]]))
#  should return "Buy them all!".
print(buy_items(["100.00", "CAD"], [["20.00", "USD"], ["15.00", "EUR"], ["10.00", "GBP"], ["6000", "JPY"], ["5.00", "CAD"], ["10.00", "USD"]]))
#  should return "Buy the first 3 items.".
print(buy_items(["5000", "JPY"], [["3.00", "USD"], ["1000", "JPY"], ["5.00", "CAD"], ["2.00", "EUR"], ["4.00", "USD"], ["2000", "JPY"]]))
#  should return "Buy them all!".
print(buy_items(["200.00", "USD"], [["50.00", "USD"], ["40.00", "EUR"], ["30.00", "GBP"], ["5000", "JPY"], ["25.00", "CAD"], ["20.00", "USD"]]))
#  should return "Buy the first 5 items.".
