#N3
str1 = input("Введите строку: ")
AAA = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
count_AAA = 0
for letter in str1:
    if letter in AAA:
        count_AAA += 1
print(f"Количество гласных букв в строке: {count_AAA}")
#N4
fruits = ['Apple', 'Grape', 'Peach', 'Banana', 'Orange']
count = len(fruits)
fruits.sort()
print("Количество элементов в списке:", count)
print("Отсортированный список:", fruits)
#N5
numbers = [4, 8, 10, -1, 40, -34, 15]
count1 = 0
for i in numbers:
    if i < 0:
        count1 += 1
print('Все числа с минусом: ', count1)
#N6
numbers1 = [1, 3, 5, 7, 213, 12, 17293]
def count_list(numbers1):
    total = sum(numbers1)
    return total
result = count_list(numbers1)
print("Сумма элементов списка:", result)
#N7
first_name = input("Введите ваше имя: ")
last_name = input("Введите вашу фамилию: ")
age = input("Введите ваш возраст: ")
user = {
    "firstname": first_name,
    "lastname": last_name,
    "age": age
}
print("Данные пользователя:", user)
#N9
notes_of_exams = {
    'History' : 3,
    'Maths' : 4,
    'English' : 4,
    'Informatica' : 5,
    'Literature' : 5
}
print(notes_of_exams)
sum = 0
for i in notes_of_exams.values():
      sum += i
print("Средний балл: ", sum / len(notes_of_exams)