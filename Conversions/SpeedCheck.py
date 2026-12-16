def speed_check(speed_mph, speed_limit_kph):
    speed_kmh = speed_mph * 1.609344

    check =''

    if speed_kmh > speed_limit_kph+5:
        check = "Ticket"
    elif speed_kmh <= speed_limit_kph:
        check = "Not Speeding"
    elif speed_kmh <= speed_limit_kph+5:
        check = "Warning"

    return check


print(speed_check(30, 70))
# should return "Not Speeding".
print(speed_check(40, 60))
# should return "Warning".
print(speed_check(40, 65))
# should return "Not Speeding".
print(speed_check(60, 90))
# should return "Ticket".
print(speed_check(65, 100))
# should return "Warning".
print(speed_check(88, 40))
# should return "Ticket".