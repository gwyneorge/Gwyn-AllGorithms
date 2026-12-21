DAYLIGHT_HOURS = {
    -90: 24,
    -75: 23,
    -60: 21,
    -45: 15,
    -30: 13,
    -15: 12,
    0: 12,
    15: 11,
    30: 10,
    45: 9,
    60: 6,
    75: 2,
    90: 0,
}


def daylight_hours(latitude):
    snapped = max(-90, min(90, round(latitude / 15) * 15))
    return DAYLIGHT_HOURS.get(snapped)


print(daylight_hours(45))
# should return 9.
print(daylight_hours(0))
# should return 12.
print(daylight_hours(-90))
# should return 24.
print(daylight_hours(-10))
# should return 12.
print(daylight_hours(23))
# should return 10.
print(daylight_hours(88))
# should return 0.
print(daylight_hours(-33))
# should return 13.
print(daylight_hours(70))
# should return 2.