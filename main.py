import random

number = random.randint(0, 10)

print("Привет ты попал в игру угадай число!От 0 до 10")

while True:
    user_int = input("Введи число: ")

    if not user_int.isdigit():
        print("Я жду цифру!")
        continue

    user_numebr = int(user_int)

    if user_numebr == number:
        print("Ты угадал!!!")
        break
    elif user_numebr > number:
        print("Меньше")

    elif user_numebr < number:
        print("Больше")
