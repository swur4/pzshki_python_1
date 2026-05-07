#Приложение БЮРО ПО ТРУДОУСТРОЙСТВУ для некоторой организации. БД
#должна содержать таблицу Работник со следующей структурой записи: фамилия, имя,
#отчество, возраст, пол, профессия, стаж работы.
import sqlite3

# Создаем базу данных
conn = sqlite3.connect('bureau.db')
cursor = conn.cursor()

# Создаем таблицу работников
cursor.execute('''
CREATE TABLE IF NOT EXISTS workers (
    id INTEGER PRIMARY KEY,
    last_name TEXT,
    first_name TEXT, 
    age INTEGER,
    gender TEXT,
    profession TEXT,
    experience INTEGER
)
''')
conn.commit()

def add_worker():
    print("\nДобавить работника:")
    last = input("Фамилия: ")
    first = input("Имя: ")
    age = int(input("Возраст: "))
    gender = input("Пол (м/ж): ")
    prof = input("Профессия: ")
    exp = int(input("Стаж: "))

    cursor.execute('INSERT INTO workers VALUES (NULL, ?, ?, ?, ?, ?, ?)',
                   (last, first, age, gender, prof, exp))
    conn.commit()
    print("Добавлен!")

def show_all():
    cursor.execute('SELECT * FROM workers')
    people = cursor.fetchall()

    print("\nВсе работники:")
    for p in people:
        print(f"{p[1]} {p[2]}, {p[3]} лет, {p[5]}, стаж {p[6]}")


def find_by_prof():
    prof = input("\nПрофессия для поиска: ")
    cursor.execute('SELECT * FROM workers WHERE profession = ?', (prof,))
    people = cursor.fetchall()

    if people:
        for p in people:
            print(f"{p[1]} {p[2]} - стаж {p[6]} лет")
    else:
        print("Не найдено")


while True:
    print("\n1 - Добавить")
    print("2 - Показать всех")
    print("3 - Найти по профессии")
    print("0 - Выход")

    choice = input("Выберите: ")

    if choice == '1':
        add_worker()
    elif choice == '2':
        show_all()
    elif choice == '3':
        find_by_prof()
    elif choice == '0':
        break

conn.close()