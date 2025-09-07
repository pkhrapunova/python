#Храпунова лаба 9
#Задание 2. Изменить программу (ЛР6 з.2) используя модуль threading для мультипоточных программ.
#17.Дан строковый файл, содержащий даты в формате «день/месяц/год», причем под день и месяц отводится по две позиции, а под год — четыре (например, «16/04/2020»). Создать два файла целых чисел, первый из которых содержит значения дней, а второй — значения месяцев для дат из исходного строкового файла (в том же порядке).

import threading

input_file_path = "9_2.txt"
output_days_file_path = "days.txt"
output_months_file_path = "months.txt"

days = []
months = []

def read_dates():
    print("Поток чтения начал работу")
    try:
        with open(input_file_path, "r", encoding="utf-8") as input_file:
            lines = input_file.readlines()

            for line in lines:
                line = line.strip()
                if len(line) == 10 and line[2] == '/' and line[5] == '/':
                    day = line[:2]
                    month = line[3:5]
                    days.append(day)
                    months.append(month)
                else:
                    print(f"Ошибка: строка '{line}' не соответствует формату 'день/месяц/год'.")
        print("Поток чтения завершил работу")
    except FileNotFoundError:
        print(f"Файл '{input_file_path}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка при чтении: {e}")

def write_dates():
    print("Поток записи начал работу")
    try:
        with open(output_days_file_path, "w", encoding="utf-8") as days_file:
            for day in days:
                days_file.write(day + "\n")

        with open(output_months_file_path, "w", encoding="utf-8") as months_file:
            for month in months:
                months_file.write(month + "\n")
        print("Поток записи завершил работу")
    except Exception as e:
        print(f"Произошла ошибка при записи: {e}")

read_thread = threading.Thread(target=read_dates)
write_thread = threading.Thread(target=write_dates)

read_thread.start()
read_thread.join() 

write_thread.start()
write_thread.join()  
