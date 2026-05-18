import random

def get_user_choice():
    choice = input("Введи камень, ножницы или бумага: ").lower()
    while choice not in ["камень", "ножницы", "бумага"]:
        print("Ошибка ввода. Повтори попытку.")
        choice = input("Введи камень, ножницы или бумага: ").lower()
    return choice

def get_computer_choice():
    return random.choice(["камень", "ножницы", "бумага"])

def get_result(user, computer):
    if user == computer:
        return "Ничья"
    win_rules = {"камень": "ножницы", "ножницы": "бумага", "бумага": "камень"}
    if win_rules[user] == computer:
        return "Ты выиграл"
    return "Ты проиграл"

def main():
    print("Игра запущена")
    while True:
        user = get_user_choice()
        computer = get_computer_choice()
        print(f"Компьютер: {computer}")
        print(get_result(user, computer))
        repeat = input("Продолжить игру? (да/нет): ").lower()
        if repeat != "да":
            print("Сессия завершена")
            break

if __name__ == "__main__":
    main()