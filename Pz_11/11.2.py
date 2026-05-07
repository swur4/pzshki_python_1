#2. Из предложенного текстового файла (text18-17.txt) вывести на экран его содержимое,
#количество знаков препинания. Сформировать новый файл, в который поместить текст в
#стихотворной форме предварительно поставив последнюю строку между первой и второй.

with open('text18-7.txt', 'r', encoding='utf-16') as f:
    content = f.read()

print("Содержимое файла:")
print(content)

punctuation_marks = '''!()-[]{};:'",<>./?@#$%^&*_~'''
punctuation_count = sum(1 for char in content if char in punctuation_marks)
print(f"\nКоличество знаков препинания: {punctuation_count}")

lines = content.strip().split('\n')

if len(lines) >= 3:
    new_lines = [lines[0], lines[-1]] + lines[1:-1]
else:
    new_lines = lines

new_content = '\n'.join(new_lines)

with open('poem_rearranged.txt', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("\nНовый файл poem_rearranged.txt создан успешно!")
print("\nПреобразованный текст:")
print(new_content)