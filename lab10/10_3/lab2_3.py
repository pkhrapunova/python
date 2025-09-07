#Храпунова лаба 2 Задание 3 вариант 17 
#Дано вещественное число ε (> 0)… Последовательность вещественных чисел Aк определяется следующим образом: A1 = 1, A2 = 2,Aк = (A_к-2 + 2*A_k-1)/3, K = 3,4, … 
# Найти первый из номеров К, для которых выполняется условие |Ак- Ак-1| < ε и вывести этот номер, а также числа Ак-1  и Aк.

def find_k(epsilon: float) -> tuple[int, float, float]:
    if not isinstance(epsilon, (int, float)) or epsilon <= 0:
        raise ValueError("epsilon must be a positive number.")

    A_prev = 1.0  
    A_curr = 2.0  
    k = 3

    while abs(A_curr - A_prev) >= epsilon:
        A_next = (A_prev + 2 * A_curr) / 3
        A_prev = A_curr
        A_curr = A_next
        k += 1

    return k, A_prev, A_curr
