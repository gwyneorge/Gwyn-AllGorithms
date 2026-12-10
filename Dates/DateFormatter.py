"""
with out datetime
MONTHS = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12,
}

def format_number(num):
    return f"{num:02d}" if num < 10  else num

def format_date(date_string):
    date,year = date_string.split(", ")
    month, day = date.split(" ")

    return f"{year}-{format_number(MONTHS[month])}-{format_number(int(day))}"
"""

import datetime as dt
import re

def format_date(date_string):
    match = re.fullmatch(r"(.+,\s*)(\d{3})", date_string)
    # re is needed because the year needs to be 4 chars. This fix would break the test case in free code camp thought
    if match:
        date_string = match.group(1) + "0" + match.group(2)

    return dt.datetime.strftime(dt.datetime.strptime(date_string, "%B %d, %Y"),"%Y-%m-%d")



print(format_date("December 6, 2025"))
#should return "2025-12-06".
print(format_date("January 1, 2000"))
#should return "2000-01-01".
print(format_date("November 11, 1111"))
#should return "1111-11-11".
print(format_date("September 7, 512"))
#should return "512-09-07".
print(format_date("May 4, 1950"))
#should return "1950-05-04".
print(format_date("February 29, 1992"))
#should return "1992-02-29".