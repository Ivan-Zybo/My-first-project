import json
#N2
value_for_kg = float(input('Введи стоимость одного кило конфет: '))
N = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
for kg in range(1, 11):
    value = value_for_kg * kg
    print(f"Стоимость {kg} кг конфет: {value} рублей")
#N8
login = input("Enter login: ")
password = input("Enter password: ")
passwords = {
    "login": login,
    "password": password
}
def save_password( filename):
    with open(filename, 'w') as file:
        json.dump(passwords, file)
save_password('passwords.json')
print("Логин и пароль успешно сохранены в файл passwords.json")