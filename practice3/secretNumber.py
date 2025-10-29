import random

start = 1
end = 40
attempts = 3

secret_number = random.randint(start, end)

print(f"Угадайте число от {start} до {end}. После {attempts} попыток вы получите подсказку!")

attempt_count = 0
hint_given = False

while True:
    attempt_count += 1
    guess = int(input(f"Попытка {attempt_count}. Ваш вариант: "))

    if guess == secret_number:
        print("Поздравляем! Вы угадали число!")
        break
    elif guess > secret_number:
        print("Загаданное число меньше")
    else:
        print("Загаданное число больше")

    if attempt_count >= attempts and not hint_given:
        if secret_number % 2 == 0:
            print("Подсказка: загаданное число четное")
        else:
            print("Подсказка: загаданное число нечетное")
        hint_given = True