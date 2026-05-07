#1. Средствами языка Python сформировать текстовый файл (.txt), содержащий
#последовательность из целых положительных и отрицательных чисел. Сформировать
#новый текстовый файл (.txt) следующего вида, предварительно выполнив требуемую
#обработку элементов
with open('numbers.txt', 'w', encoding='utf-8') as f:
    f.write("5 -3 8 -2 12 -4 6 9 -7 3")

with open('numbers.txt', 'r', encoding='utf-8') as f:
    numbers = list(map(int, f.read().split()))

count = len(numbers)
product = 1
for num in numbers:
    product *= num

pairs_count = 0
for i in range(len(numbers) - 1):
    if (numbers[i] * numbers[i + 1]) % 3 == 0:
        pairs_count += 1

with open('result.txt', 'w', encoding='utf-8') as f:
    f.write("Исходные данные: " + ' '.join(map(str, numbers)) + '\n')
    f.write(f"Количество элементов: {count}\n")
    f.write(f"Произведение элементов: {product}\n")
    f.write(f"Количество пар, для которых произведение элементов делится на 3: {pairs_count}\n")

print("Файл result.txt создан успешно!")