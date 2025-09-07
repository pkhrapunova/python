# mypackage/enter2.py

def enter2():
    while True:
        D = input("Введите величину угла (0 < D < 360): ")
        if D.replace('.', '', 1).isdigit():
            D = float(D)
            if 0 < D < 360:
                return D
            else:
                print("Угол должен быть в диапазоне от 0 до 360 градусов.")
        else:
            print("Некорректный ввод. Пожалуйста, введите число.")