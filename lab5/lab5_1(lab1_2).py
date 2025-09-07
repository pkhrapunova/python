#Храпунова лаба 5 Задание ЛР1 з.2 
#Задание. Выполнить обработку ошибок с помощью конструкции try..except..[finally] для задания ЛР1 з.2, ЛР2 з.1, ЛР 3 з.1. Для каждого задания сгенерировать исключение raise.

import math


def enter(prompt):
    while True:
        try:
            x = input(f"Введите {prompt}: ")
            x = float(x)
            return x
        except ValueError:
            print(f"Ошибка: '{x}' не является числом. Пожалуйста, введите число.")


try:
    x = enter("x")
    y = enter("y")
    z = enter("z")

    if abs(z % math.pi - math.pi / 2) < 1e-10:
        raise ValueError("Ошибка: тангенс для этого значения z неопределен.")

    u = (math.pow(9 + abs(x - y**2), 1/3)) / (x**2 + y**2 + 2) - math.exp(abs(x - y)) * math.tan(z)**3
    print("u = ", u)

except ValueError as e:
    print(e)
except ZeroDivisionError:
    print("Ошибка: деление на ноль.")
finally:
    print("Программа завершена.")    