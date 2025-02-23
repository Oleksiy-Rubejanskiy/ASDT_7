def greet_user():
    name = input("Введите ваше имя: ").strip()
    if name:
        print(f"Привет, {name}! Добро пожаловать в мир ASDT!")
    else:
        print("Привет, незнакомец! В следующий раз введи свое имя 😊")

if __name__ == "__main__":
    greet_user()
