print('               Your type: ')
print('seconds: [1] | minutes: [2] | hours: [3]')
type = int(input(''))
values = {
    1:1000,
    2:60000,
    3:3600000
}
value = int(input('Your values: '))
print('Your Milliseconds: ',value * values[type])