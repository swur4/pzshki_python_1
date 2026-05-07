#Сгенерировать двумерный список на произвольное количество элементов, в которой
#задается преобразование от предыдущего элемента к следующему на произвольное
#значение.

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

print("Сгенерированный двумерный список:")
for row in matrix:
    print(row)