# iretard calculation based on font size of 16 needs work
import sys

while True:
    print('Your type: ')
    print('em: [1] | px: [2] | QUIT: [0]')
    user_input = int(input(''))
    if user_input == 0:
        sys.exit()
    values = {
        1:16,
        2:0.063
    }
    value = int(input('Your values: '))
    print('Your Milliseconds: ',value * values[user_input])
