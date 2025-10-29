import random

def get_computer_choice():
    return random.choice(['камень', 'ножницы', 'бумага'])

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return 'ничья'
    elif (
        (user_choice == 'камень' and computer_choice == 'ножницы') or
        (user_choice == 'ножницы' and computer_choice == 'бумага') or
        (user_choice == 'бумага' and computer_choice == 'камень')
    ):
        return 'игрок'
    else:
        return 'компьютер'

def main():
    user_wins = 0
    computer_wins = 0
    choices = ['камень', 'ножницы', 'бумага']

    print("Добро пожаловать в игру 'Камень – Ножницы – Бумага'!")
    print("Игра идет до 3 побед. Поехали!\n")

    while user_wins < 3 and computer_wins < 3:
        user_choice = input("Ваш ход (камень / ножницы / бумага): ").strip().lower()

        if user_choice not in choices:
            print("Некорректный ввод! Пожалуйста, введите 'камень', 'ножницы' или 'бумага'.\n")
            continue

        computer_choice = get_computer_choice()
        print(f"Компьютер выбрал: {computer_choice}")

        winner = determine_winner(user_choice, computer_choice)

        if winner == 'игрок':
            user_wins += 1
            print("Вы выиграли этот раунд!")
        elif winner == 'компьютер':
            computer_wins += 1
            print("Компьютер выиграл этот раунд!")
        else:
            print("Ничья!")

        print(f"Счёт: Вы — {user_wins}, Компьютер — {computer_wins}\n")

    if user_wins == 3:
        print("Поздравляем! Вы выиграли игру!")
    else:
        print("Компьютер выиграл игру. Попробуйте ещё раз!")