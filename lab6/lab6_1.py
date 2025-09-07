#Храпунова лаба 6 Вариант 17
# Задание 1. Даны данные, которые хранятся в файле (.txt), выполнить задание и записать результат выполнения в тот же файл. Выполнить обработку ошибок.
# 17. Дана строка-предложение. Зашифровать ее, поместив вначале все символы, расположенные на четных позициях строки, а затем, в обратном порядке, все символы, расположенные на нечетных позициях (например, строка «Программа» превратится в «ргамамроП»).

file_path = "c:/Users/pkhra/Downloads/lab6/1.txt"
try:
    with open(file_path, "r+", encoding="utf-8") as file1:
        read_file = file1.read().strip() 

        even_chars = read_file[1::2]
        odd_chars = read_file[0::2]  


        encrypted_string = even_chars + odd_chars[::-1] 

        file1.seek(0)
        file1.write(encrypted_string)  
        file1.truncate()

except FileNotFoundError:
    print("Ошибка: Файл '1.txt' не найден. Убедитесь, что файл существует.")
except Exception as e:
    print(f"Произошла ошибка: {e}")