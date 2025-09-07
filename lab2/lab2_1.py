#Взодится натуральное число х. Определить, что оно не кратно трем и не кратно пяти (одновременно). Вывести на экран полученное булево значение (True или False).
while True:
    x = input("Введите x: ")
    if x.isdigit() and int(x) > 0: 
        x = int(x)
        break
    else:
        print("Некорректный ввод, натуральное число x.")

if not (x % 3 == 0 or x % 5 == 0): 
    print(True)
else:
    print(False)
