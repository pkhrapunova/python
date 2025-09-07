#Храпунова лаба 7 Вариант 17
#Задание 4 (генераторы списков): Входные данных – запрашивать у пользователя, результат сохранять в файл.
#17.Вводятся названия стран в одну строчку через пробел. С помощью list comprehension сформировать список,
#  состоящий из названий стран, в которых присутствует фрагмент «ро» (без учёта регистра). 


def filter_countries():
    try:
        input_str = input("Введите названия стран через пробел: ").strip()
        
        if not input_str:
            raise ValueError("Не введено ни одной страны")
        

        countries = input_str.split()
        
        filtered = [country for country in countries 
                  if 'ро' in country.lower() or 'РО' in country.upper()]
        

        with open('result.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(filtered))
        
    
    except ValueError as ve:
        print(f"Ошибка: {ve}")
    except Exception as e:
        print(f"Произошла неизвестная ошибка: {e}")


filter_countries()