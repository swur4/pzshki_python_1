# Создайте класс «Матрица», который имеет атрибуты количества строк и столбцов.
#Добавьте методы для сложения, вычитания и умножения матриц.
class Matrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.data = [[0] * cols for _ in range(rows)]

    def fill(self, start, step):
        current = start
        for i in range(self.rows):
            for j in range(self.cols):
                self.data[i][j] = current
                current += step

    def add(self, other):
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = self.data[i][j] + other.data[i][j]
        return result

    def subtract(self, other):
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = self.data[i][j] - other.data[i][j]
        return result

    def multiply(self, other):
        result = Matrix(self.rows, other.cols)
        for i in range(self.rows):
            for j in range(other.cols):
                for k in range(self.cols):
                    result.data[i][j] += self.data[i][k] * other.data[k][j]
        return result

    def __str__(self):
        return '\n'.join([' '.join(map(str, row)) for row in self.data])


rows = int(input("Введите количество строк: "))
cols = int(input("Введите количество столбцов: "))
start = int(input("Введите начальное значение: "))
step = int(input("Введите шаг преобразования: "))

A = Matrix(rows, cols)
A.fill(start, step)

print("\nМатрица A:")
print(A)

rows2 = int(input("\nВведите количество строк для второй матрицы: "))
cols2 = int(input("Введите количество столбцов для второй матрицы: "))
start2 = int(input("Введите начальное значение: "))
step2 = int(input("Введите шаг преобразования: "))

B = Matrix(rows2, cols2)
B.fill(start2, step2)

print("\nМатрица B:")
print(B)

# Операции
print("\nA + B:")
if rows == rows2 and cols == cols2:
    print(A.add(B))
else:
    print("Нельзя сложить")

print("\nA - B:")
if rows == rows2 and cols == cols2:
    print(A.subtract(B))
else:
    print("Нельзя вычесть")

print("\nA * B:")
if cols == rows2:
    print(A.multiply(B))
else:
    print("Нельзя умножить")