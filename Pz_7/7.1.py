#Дана строка. Преобразовать в ней все строчные буквы (как латинские, так и русские)
#в прописные.

import random

letters = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюяabcdefghijklmnopqrstuvwxyz'
text = ''.join(random.choices(letters, k=20))
print("Исходная строка:", text)
print("Результат:", text.upper())