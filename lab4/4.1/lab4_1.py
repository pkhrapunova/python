#Храпунова лаба 4 Задание 1
#Задание 1. Используя лабораторную работу № 3 (задание 1) создать модуль.
from mymodule import *

A1 = enter("A1")
B1 = enter("B1")
C1 = enter("C1")

A1, B1, C1 = ShiftLeft3(A1, B1, C1)
print(f"После сдвига: A1 = {A1}, B1 = {B1}, C1 = {C1}")

A2 = enter("A2")
B2 = enter("B2")
C2 = enter("C2")

A2, B2, C2 = ShiftLeft3(A2, B2, C2)
print(f"После сдвига: A2 = {A2}, B2 = {B2}, C2 = {C2}")