#Храпунова лаба 7 Вариант 17
#Задание 3 (словари, кортежи, множества): Входные данные – запрашивать у пользователя, результат выводить в консоль. Выполнить обработку ошибок. 
#17.Вводятся номера телефонов в формате:
# +7xxxxxxxxxx
# +6xxxxxxxxxx
# +7xxxxxxxxxx
# +5xxxxxxxxxx
# …
# пока не будет введена пустая строка. Здесь x – это цифры. Необходимо сформировать словарь, в котором ключами будут коды стран: «+7», «+5», «+6», «+8», …, а значениями – список соответствующих номеров телефонов.


def process_phone_numbers():
    phone_dict = {}  
    
    print("Вводите номера телефонов в формате +КодНомер")
    print("Для завершения ввода оставьте строку пустой и нажмите Enter")
    
    while True:
        try:
            phone_input = input().strip()
            
            if not phone_input:
                break
                
            if not phone_input.startswith('+') or len(phone_input) < 2 or not phone_input[1:].isdigit():
                raise ValueError("Номер должен быть в формате +КодНомер (только цифры после +)")
            
            country_code = phone_input[:2]
            

            if country_code not in phone_dict:
                phone_dict[country_code] = []
            phone_dict[country_code].append(phone_input)
            
        except ValueError as ve:
            print(f"Ошибка: {ve}. Попробуйте еще раз.")
        except Exception as e:
            print(f"Произошла неизвестная ошибка: {e}. Попробуйте еще раз.")
    
    for code, numbers in sorted(phone_dict.items()):
        print(f"{code}: {numbers}")


process_phone_numbers()

# +79161234567
# +79031112233
# +5551234567
# +79159998877
# +666123456
# +5557654321