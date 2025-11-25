
# name=input()
# if "К" in name:
#     print('Привет, друг, ты лучший!')
#
# else:
#     print('Тебе еще нельзя')
pin=1234
print('Введите пин-код')
user_pin=int(input())

if user_pin == pin:
    print('Какую сууму вы хотите снять?')
    user_pin = int(input())
else:
    print('Ошибка ввода, у вас осталось 2 попытки')
    user_pin = int(input())

if user_pin == pin:
    print('Какую сууму вы хотите снять?')
    user_pin = int(input())
else:
    print('Ошибка ввода, у вас осталось 1 попытка')
    user_pin = int(input())
if user_pin == pin:
    print('Какую сууму вы хотите снять?')
    user_pin = int(input())
else:
    print('Ошибка ввода, карта заблокирована')

