#Храпунова лаба 7 Вариант 17
#Задание 2 (многомерные списки/вложенные списки): Условие вида: «дана матрица» означает, что дан многомерный список размера M×N. 
# Исходный список загружать с файла, результат – выводить в консоль. Выполнить обработку ошибок.
#17.Дана квадратная матрица A порядка M. Найти среднее арифметическое элементов каждой ее диагонали, параллельной главной (начиная с одноэлементной диагонали A1,M).

def process_matrix():
    try:
        with open('input7_2.txt', 'r') as file:
            lines = file.readlines()
            M = len(lines)
            A = []
            
            for line in lines:
                row = list(map(int, line.strip().split()))
                if len(row) != M:
                    raise ValueError("Матрица не квадратная")
                A.append(row)
        
        if M == 0:
            print("Ошибка: файл пуст или матрица не содержит элементов")
            return
        
        results = []
        
        for p in range(M-1, -1, -1):
            diagonal = []
            i, j = 0, p
            while i < M and j < M:
                diagonal.append(A[i][j])
                i += 1
                j += 1
            avg = sum(diagonal) / len(diagonal) if diagonal else 0
            results.append(avg)
            print(f"Диагональ, начинающаяся с A[1][{p+1}]: {diagonal}, среднее: {avg:.2f}")
        
        for p in range(1, M):
            diagonal = []
            i, j = p, 0
            while i < M and j < M:
                diagonal.append(A[i][j])
                i += 1
                j += 1
            avg = sum(diagonal) / len(diagonal) if diagonal else 0
            results.append(avg)
            print(f"Диагональ, начинающаяся с A[{p+1}][1]: {diagonal}, среднее: {avg:.2f}")
        
    
    except FileNotFoundError:
        print("Ошибка: файл 'input7_2.txt' не найден")
    except ValueError as ve:
        print(f"Ошибка: {ve}")

process_matrix()