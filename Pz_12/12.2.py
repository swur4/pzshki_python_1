#Составить генератор (yield), который переведет символы строки из верхнего
#регистра в нижний.
def generator(text):
    for char in text:
        yield char.lower()

text = "Hello WORLD! ПрИвЕт 123"
print(f"Исходная строка: {text}")

print("Результат через генератор:")
result = ''.join(generator(text))
print(result)

print("\nПоэлементный вывод:")
gen = generator(text)
for char in gen:
    print(char, end='')