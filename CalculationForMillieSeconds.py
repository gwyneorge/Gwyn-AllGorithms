import sys

while True:
    print('Your type: ')
    print('seconds: [1] | minutes: [2] | hours: [3] | QUIT: [0]')
    user_input = int(input(''))
    if user_input == 0:
        sys.exit()
    values = {
        1:1000,
        2:60000,
        3:3600000
    }
    value = int(input('Your values: '))
    print('Your Milliseconds: ',value * values[user_input])