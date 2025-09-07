#Храпунова лаба 9
#Задание 1. Изменить программу (ЛР6 з.1): осуществить чтение данных из файла посредством одного потока и запись данных в другом потоке. Названия файла должны отличаться.
#Дана строка-предложение. Зашифровать ее, поместив вначале все символы, расположенные на четных позициях строки, а затем, в обратном порядке, все символы, расположенные на нечетных позициях (например, строка «Программа» превратится в «ргамамроП»).
import threading

read_content = ""

input_file_path = "9_1.txt"
output_file_path = "9_1_result.txt"

def read_from_file():
    global read_content
    print("Поток чтения начал работу")
    try:
        with open(input_file_path, "r", encoding="utf-8") as file:
            read_content = file.read().strip()
        print("Поток чтения завершил работу")
    except FileNotFoundError:
        print("Ошибка: Файл '1.txt' не найден.")
    except Exception as e:
        print(f"Произошла ошибка при чтении: {e}")

def write_to_file():
    print("Поток записи начал работу")
    try:
        even_chars = read_content[1::2]
        odd_chars = read_content[0::2]
        encrypted_string = even_chars + odd_chars[::-1]

        with open(output_file_path, "w", encoding="utf-8") as file:
            file.write(encrypted_string)
        print("Поток записи завершил работу")
    except Exception as e:
        print(f"Произошла ошибка при записи: {e}")

read_thread = threading.Thread(target=read_from_file)
write_thread = threading.Thread(target=write_to_file)

read_thread.start()
read_thread.join()  

write_thread.start()
write_thread.join()  
