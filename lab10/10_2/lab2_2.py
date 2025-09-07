#Храпунова лаба 2 Задание 2 вариант 17 
#Дано вещественное число А и целое число N (> 0). Используя один цикл, найти сумму 1 + A + A2 + A3 + … + AN

def geometric_sum(a: float, n: int) -> float:
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer.")
    if not isinstance(a, (int, float)):
        raise ValueError("a must be a number.")

    sum_result = 1
    current_term = 1
    for _ in range(1, n + 1):
        current_term *= a
        sum_result += current_term
    return sum_result