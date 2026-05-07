#Из исходного текстового файла (experience.txt) выбрать стаж работы. Посчитать
#количество полученных элементов.
with open('experience.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

experience_list = []
for line in lines:
    line = line.strip()
    if line and not line.startswith('Стаж') and not line.startswith('Иванов'):  # Пропускаем заголовки
        parts = line.split('\t')
        if len(parts) > 1:
            experience = parts[-1].strip()
            experience_list.append(experience)

print("Стаж работы сотрудников:")
for i, exp in enumerate(experience_list, 1):
    print(f"{i}. {exp}")

print(f"\nКоличество элементов: {len(experience_list)}")