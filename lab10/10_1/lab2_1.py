#Храпунова лаба 2 Задание 1 вариант 17 
#Взодится натуральное число х. Определить, что оно не кратно трем и не кратно пяти (одновременно). Вывести на экран полученное булево значение (True или False).

def check_number(x: int) -> bool:
    if not isinstance(x, int) or x <= 0:
        raise ValueError("x must be a natural number (positive integer).")
    return not (x % 3 == 0 or x % 5 == 0)
