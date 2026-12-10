import datetime

def days_until_weekend(date_string):
    date_string = datetime.datetime.strptime(date_string, "%Y-%m-%d").date()

    match date_string.strftime("%A"):
        case 'Monday':
            result = '5 days'
        case 'Tuesday':
            result = '4 days'
        case 'Wednesday':
            result = '3 days'
        case 'Thursday':
            result = '2 days'
        case 'Friday':
            result = '1 day'
        case _:
            return "It's the weekend!"

    return f'{result} until the weekend.'

def days_until_weekend_v2(date_string: str) -> str:
    weekday = datetime.date.fromisoformat(date_string).weekday()  # Mon=0 ... Sun=6

    if weekday >= 5:
        return "It's the weekend!"

    days = 5 - weekday
    return f"{days} day{'s' if days != 1 else ''} until the weekend."

print(days_until_weekend("2025-11-14")) # should return "1 day until the weekend.".
print(days_until_weekend("2025-01-01")) # should return "3 days until the weekend.".
print(days_until_weekend("2025-12-06")) # should return "It's the weekend!".
print(days_until_weekend("2026-01-27")) # should return "4 days until the weekend.".
print(days_until_weekend("2026-09-07")) # should return "5 days until the weekend.".
print(days_until_weekend("2026-11-29")) # should return "It's the weekend!"
