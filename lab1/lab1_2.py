import math

while True:
    x = input("Введите x: ")
    if x.replace('.', '', 1).isdigit() or (x[0] == '-' and x[1:].replace('.', '', 1).isdigit()):
        x = float(x)
        break
    else:
        print("Некорректный ввод, введите число для x.")

while True:
    y = input("Введите y: ")
    if y.replace('.', '', 1).isdigit() or (y[0] == '-' and y[1:].replace('.', '', 1).isdigit()):
        y = float(y)
        break
    else:
        print("Некорректный ввод, введите число для y.")

while True:
    z = input("Введите z: ")
    if z.replace('.', '', 1).isdigit() or (z[0] == '-' and z[1:].replace('.', '', 1).isdigit()):
        z = float(z)
        break
    else:
        print("Некорректный ввод, введите число для z.")

if (z % math.pi == math.pi / 2):
    print("Ошибка: тангенс для этого значения z неопределен.")
else:
    u = (math.pow(9 + abs(x - y**2), 1/3)) / (x**2 + y**2 + 2) - math.exp(abs(x - y)) * math.tan(z)**3
    print("u = ", u)
