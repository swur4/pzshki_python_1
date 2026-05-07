#.В последовательности на n целых чисел умножить все элементы на последний
#минимальный элемент.
n = int(input("Введите количество чисел: "))
numbers = []

for i in range(n):
    num = int(input(f"Введите число {i+1}: "))
    numbers.append(num)

print(f"Исходная последовательность: {numbers}")

min_element = min(numbers)

last_min_index = len(numbers) - 1 - numbers[::-1].index(min_element)
last_min_element = numbers[last_min_index]

print(f"Последний минимальный элемент: {last_min_element} (на позиции {last_min_index + 1})")

result = [x * last_min_element for x in numbers]

print(f"Результат: {result}")