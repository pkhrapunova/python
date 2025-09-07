#Дано вещественное число А и целое число N (> 0). Используя один цикл, найти сумму 1 + A + A2 + A3 + … + AN

while True:
    a = input("Введите a: ")
    if a.replace('.', '', 1).isdigit() or (a[0] == '-' and a[1:].replace('.', '', 1).isdigit()):
        a = float(a)
        break
    else:
        print("Некорректный ввод, введите число для a.")

while True:
    n = input("Введите n: ")
    if n.isdigit() and int(n) > 0: 
        n = int(n)
        break
    else:
        print("Некорректный ввод, целое число n.")        

sum_result = 1  
current_term = 1  

for i in range(1, n + 1):
    current_term *= a  
    sum_result += current_term 

print(f"Сумма 1 + A + A^2 + ... + A^N = {sum_result}")
