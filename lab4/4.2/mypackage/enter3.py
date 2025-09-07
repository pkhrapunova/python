# mypackage/enter3.py

def enter3(prompt):
    while True:
        x = input("Введите целое число " + prompt + ": ")
        if x.lstrip('-').isdigit():
            return int(x)
        else:
            print("Некорректный ввод. Пожалуйста, введите целое число.")