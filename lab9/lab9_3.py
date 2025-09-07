#Храпунова лаба 9
#Задание 3. Измените программу (ЛР7 з.2) так, чтобы один поток (процесс) осуществлял чтение данных из файла, а три других потока (процесса) осуществляли их запись в файл. У каждого потока (процесса) свой файл для записи данных.
#17.Дана квадратная матрица A порядка M. Найти среднее арифметическое элементов каждой ее диагонали, параллельной главной (начиная с одноэлементной диагонали A1,M).

import threading

input_file = '9_3.txt'
output_files = ['out1.txt', 'out2.txt', 'out3.txt']

results = []

def read_matrix():
    print("Поток чтения начал работу")
    try:
        with open(input_file, 'r') as file:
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

        for p in range(M - 1, -1, -1):
            diagonal = []
            i, j = 0, p
            while i < M and j < M:
                diagonal.append(A[i][j])
                i += 1
                j += 1
            avg = sum(diagonal) / len(diagonal)
            results.append(avg)

        for p in range(1, M):
            diagonal = []
            i, j = p, 0
            while i < M and j < M:
                diagonal.append(A[i][j])
                i += 1
                j += 1
            avg = sum(diagonal) / len(diagonal)
            results.append(avg)

        print("поток чтения завершил работу")

    except FileNotFoundError:
        print(f"Ошибка: файл '{input_file}' не найден")
    except ValueError as ve:
        print(f"Ошибка: {ve}")
    except Exception as e:
        print(f"Ошибка при чтении матрицы: {e}")


def write_results(filename):
    print(f"Поток для '{filename}' начал работу")
    try:
        with open(filename, 'w') as f:
            for avg in results:
                f.write(f"{avg:.2f}\n")
        print(f"Поток для '{filename}' завершил работу")
    except Exception as e:
        print(f"Ошибка при записи в файл '{filename}': {e}")


reader_thread = threading.Thread(target=read_matrix)


reader_thread.start()
reader_thread.join() 


writer_threads = []
for out_file in output_files:
    t = threading.Thread(target=write_results, args=(out_file,))
    writer_threads.append(t)
    t.start()

for t in writer_threads:
    t.join()
