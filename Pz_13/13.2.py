# Генерация списка и вычисление суммы
rows = int(input("Введите количество строк: "))
cols = int(input("Введите количество столбцов: "))
start = int(input("Введите начальное значение: "))
step = int(input("Введите шаг преобразования: "))

matrix = []
current = start

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(current)
        current += step
    matrix.append(row)

print("\nСгенерированный двумерный список:")
for i, row in enumerate(matrix):
    print(f"Строка {i}: {row}")

if len(matrix) >= 2:
    sum_row1 = sum(matrix[0])
    sum_row2 = sum(matrix[1])
    total_sum = sum_row1 + sum_row2

    print(f"\nСумма первой строки: {sum_row1}")
    print(f"Сумма второй строки: {sum_row2}")
    print(f"Общая сумма первых двух строк: {total_sum}")
else:
    print("Недостаточно строк для вычисления")