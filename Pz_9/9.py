#Вариант 17. Дан словарь на 6 персон, найти и вывести их средний возраст. (Пример,
#{"Андрей": 32, "Виктор": 29, "Максим": 18, …}, среднее 26,33).

people = {}
for i in range(6):
    name = input(f"Введите имя {i+1}: ")
    age = int(input(f"Введите возраст {name}: "))
    people[name] = age

average = sum(people.values()) / len(people)
print(f"Средний возраст: {average:.2f}")