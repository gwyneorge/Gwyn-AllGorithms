# iretard calculation based on font size of 16 needs work
print('               Your type: ')
print('em: [1] | px: [2]')
type = int(input(''))
values = {
    1:16,
    2:0.063
}
value = int(input('Your values: '))
print('Your Milliseconds: ',value * values[type])