#Храпунова лаба 3 Задание 3 N = 6 
#6.Описать функцию SumRange(A, B) целого типа, находящую сумму всех целых чисел от A до B включительно (A и B — целые).
#Если A > B, то функция возвращает 0. С помощью этой функции найти суммы чисел от A до B и от B до C, если даны числа A, B, C.

def SumRange(A, B):
    if A>B:
        return 0
    sum =0
    for num in range(A, B + 1): 
        sum += num
    return sum


def enter(str):
    while True:
        x = input("Введите целое число "+str+": ")
        if x.lstrip('-').isdigit():
            return int(x)
        else:
            print("Некорректный ввод. Пожалуйста, введите целое число.")

A = enter("A")
B = enter("B")
C = enter("C")
print("Сумма чисел от A до B = ",SumRange(A,B))
print("Сумма чисел от B до C = ",SumRange(B,C))
