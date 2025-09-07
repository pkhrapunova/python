#Храпунова лаба 6 Вариант 17
#Задание 2. Даны данные, которые хранятся в файле(-ах) (.txt), выполнить задание и записать результат выполнения в тот же /другой файл (см. условие). Выполнить обработку ошибок.
#17.Дан строковый файл, содержащий даты в формате «день/месяц/год», причем под день и месяц отводится по две позиции, а под год — четыре (например, «16/04/2020»). Создать два файла целых чисел, первый из которых содержит значения дней, а второй — значения месяцев для дат из исходного строкового файла (в том же порядке).


input_file_path = "c:/Users/pkhra/Downloads/lab6/2.txt" 
output_days_file_path = "c:/Users/pkhra/Downloads/lab6/days.txt"  
output_months_file_path = "c:/Users/pkhra/Downloads/lab6/months.txt"  

try:
    with open(input_file_path, "r", encoding="utf-8") as input_file:
        lines = input_file.readlines()
        
        days = []
        months = []

        for line in lines:
            line = line.strip()

            if len(line) == 10 and line[2] == '/' and line[5] == '/':
                day = line[:2]  
                month = line[3:5] 

                days.append(day)
                months.append(month)
            else:
                print(f"Ошибка: строка '{line}' не соответствует формату 'день/месяц/год'.")

        with open(output_days_file_path, "w", encoding="utf-8") as days_file:
            for day in days:
                days_file.write(day + "\n")

        with open(output_months_file_path, "w", encoding="utf-8") as months_file:
            for month in months:
                months_file.write(month + "\n")

except FileNotFoundError:
    print(f"Файл '{input_file_path}' не найден.")
except Exception as e:
    print(f"Произошла ошибка: {e}")