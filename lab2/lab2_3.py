#Дано вещественное число ε (> 0)… Последовательность вещественных чисел Aк определяется следующим образом: A1 = 1, A2 = 2,Aк = (A_к-2 + 2*A_k-1)/3, K = 3,4, … 
# Найти первый из номеров К, для которых выполняется условие |Ак- Ак-1| < ε и вывести этот номер, а также числа Ак-1  и Aк.

while True:
    epsilon = input("Введите ε (> 0): ")
    if epsilon.replace('.', '', 1).isdigit() and float(epsilon) > 0:
        epsilon = float(epsilon)
        break
    else:
        print("Некорректный ввод, введите вещественное число для ε.")

A1 = 1
A2 = 2
A_prev = A1
A_curr = A2
k = 3

while abs(A_curr - A_prev) >= epsilon:
    A_next = (A_prev + 2 * A_curr) / 3  
    A_prev = A_curr  
    A_curr = A_next  
    k += 1  

print(f"Первый номер K, для которого |A_k - A_(k-1)| < ε: {k}")
print(f"A_{k-1} = {A_prev}, A_{k} = {A_curr}")
