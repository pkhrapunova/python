def ShiftLeft3(A,B,C):
    temp=A
    A=B
    B=C
    C=temp
    return A,B,C

def enter(str):
    while True:
        x = input("Введите "+str +": ")
        if x.replace('.', '', 1).isdigit() or (x[0] == '-' and x[1:].replace('.', '', 1).isdigit()):
            x = float(x)
            return x
        else:
            print("Некорректный ввод, введите число.")