import random
import datetime
import json

true_password = 'Rts_school_bot01'
true_login = 'Иван337'
login = input('Введи логин: ')
password = input('Введи пароль: ')
while login != true_login:
    print('Неверный логин!😡')
    login = input('Введи логин: ')
else:
    print('Верный логин!😎')
while password != true_password:
    print('Неверный пароль!😡')
    password = input('Введи пароль: ')
else:
    print('Верный пароль!😎')


print("Привет, я твой виртуальный помошник!")
bot_name = input('Как ты хочещь меня назвать?')
print(bot_name, '... хорошая идея!')
print('Для того что полностью познокомиться мне нужно узнать немного и о тебе')
name = input('Как тебя зовут?')
print('Приятно познокомиться', name)
print('Теперь мы познакомились')
print('И я бы хотел узнать...')
input('Как у тебя дела?')
print('У меня хорошо :)')
game_name = input('В какие игры ты играеш?')
print(game_name, ', я тоже мне она нравиться :3')
def funcions():
    print("Выбери команду")
    print("1 - домашка")
    print('2 - Шар гадалки')
    print('3 - Узнать время')
    print('4 - Камень-ножницы-бумага')
    print('5 - Орел и Решка')
    print('6 - Угадай число')
    print('7 - Таблица умножения')
    print('8 - Среднее арифметическое')
    print('9 - Викторина')
    print('10 - Создать заметки')
    print('11 - Угадай слово')
    print('0 - Выход')
while True:
    funcions()
    user3 = int(input("Введи число от 0-11: "))
    if user3 == 1:
        print('Давай помогу с домашкой :]')
        print('Давай помогу найти периметр')
        num1 = int(input('Назови первое число: '))
        num2 = int(input('Назови второе число: '))
        print('Периметр: ', num1 * 2 + num2 * 2)
        print(f'{name.title()}, давай погадаю тебе.')

    elif user3 == 2:
        input('Ты хочешь что-бы я погадал тебе?')
        input('Задай любой вопрос и я отвечу на него...')
        answers = ['Летит самолет разобьеться... Может быть',
                   'ИИ зказал... Никогда',
                   'Падает звезда и это... Да!',
                   'Бабка мне шепчит... Нет',
                   'Звезда падает... Возможно'
                   ]
        num = random.randint(0, len(answers) - 1)
        print(answers[num])
    elif user3 == 3:
        print(f'Привет, {name}! Чем я могу тебе помочь?')
        print('1 - Узнать время')
        print('2 - Узнать дату')
        answer = int(input('Чем тебе помочь? '))
        if answer == 1:
            date_time = datetime.datetime.now()
            print('Текущее время: ', date_time.time())
        if answer == 2:
            date_time = datetime.datetime.now()
            print('Сегодняшняя дата: ', date_time.date())
    elif user3 == 4:
        game = ['Камень', 'Ножницы', 'Бумага']
        print('Давай сыграем в камень-ножницы-бумага!')
        print('Выбери один из вариантов:')
        print(f'1 - {game[0]} \n 2 - {game[1]} \n 3 - {game[2]}')
        user = int(input('Ваш выбор (Введите число от 1 до 3):'))
        user = game[user - 1]
        print('Ваш выбор: ' + user)
        bot = random.randint(1, 3)
        bot = game[bot - 1]
        print('Выбор бота: ' + bot)
        if user == bot:
            print('Ничья.')
        elif (user == 'Камень' and bot == 'Ножницы') or \
                (user == 'Ножницы' and bot == 'Бумага') or \
                (user == 'Бумага' and bot == 'Камень'):
            print('Победа!🥳')
        else:
            print('Проигрыш😫')
    elif user3 == 5:
        game2 = ['Орел', 'Решка']
        print('Давай сыграем в Орел и Решка!')
        print('Выбери один из вариантов:')
        print(f'1 - {game2[0]} \n 2 - {game2[1]}')
        user2 = int(input('Ваш выбор (Введите число от 1 до 2):'))
        user2 = game2[user2 - 1]
        print('Ваш выбор: ' + user2)
        bot2 = random.randint(1, 2)
        bot2 = game2[bot2 - 1]
        print('Выбор бота: ' + bot2)
        coin = random.randint(1, 2)
        coin = game2[coin - 1]
        print('Монетка: ' + coin)
        if user2 == bot2 == coin:
            print('Ничья.')
        elif (user2 == 'Орел' and coin == 'Орел') or \
                (user2 == 'Решка' and coin == 'Решка'):
            print('Победа!🥳')
        else:
            print('Проигрыш😫')
    elif user3 == 6:
        guess = 7
        number_list = random.randint(1, 100)
        while guess > 0:
            user_number = int(input('Назови число от 1 до 100: '))
            guess -= 1
            if user_number > number_list:
                print('Слишком большое число, попробуй ввести что то меньше🤓')
            elif user_number < number_list:
                print('Слишком маленькое число, попробуй ввести что то больше😡')
            else:
                print('Ну чо зказать ну ты екстрасенс гребаный😑. Хочу матч реванш!👆')
                break
            if guess == 0:
                print('Ну ты лохунулся!🤣🤣')
    elif user3 == 7:
        print('Давай помогу с таблицой умножение🙃')
        num10 = 'bla bla'
        num20 = 'bla bla'
        for num1 in range(1, 10):
            for num2 in range(1, 10):
                print(f'{num1} * {num2} = {num1 * num2}')
            print('-----------')
    elif user3 == 8:
        numbers = []
        counter = 0
        answer = input('Назови любое число: ')
        while answer != 'стоп':
            numbers.append(answer)
            answer = input('Назови любое число или скажы стоп: ')
        for number in numbers:
            counter += int(number)
        print(counter / len(numbers))
    elif user3 == 9:
        questions = {
            'Какой самый популярный шутер в Роблоксе?': {'А': "Ривалс",
                                                         "Б": "Арсенал",
                                                         "В": "Фантом Форсес",
                                                         "Г": "Бэд Бизнес"
                                                         },
            "Кто защищает деревню в Майнкрафт?": {"А": "Элей",
                                                  "Б": "Разбойник",
                                                  "В": "Голем",
                                                  "Г": "Варден"},
            "Какой начальный персонаж в Бравл Старс?": {"А": "Леон",
                                                        "Б": "Шелли",
                                                        "В": "Гейл",
                                                        "Г": "Пенни"}
        }
        correct_answers = {
            'Какой самый популярный шутер в Роблоксе?': 'А',
            "Кто защищает деревню в Майнкрафт?": "В",
            "Какой начальный персонаж в Бравл Старс?": "Б"
        }
        money = 0
        lvl = 0
        for question, answers in questions.items():
            print(question)
            for num, ans in answers.items():
                print(f'{num}: {ans}')
            answer = input('Твой ответ: ')
            if answer == correct_answers[question]:
                print("Правильный ответ!")
                money += 100000
                print(f'Твой выйгрыш: {money}')
            else:
                print('Ответ неверный')
                print(f'Ваш выйгрыш: {money * 0}')
                break
            lvl += 1

    elif user3 == 10:
        notes = dict()

        def update_notes():
            global notes
            with open("notes.json", "r") as file:
                notes = json.load(file)

        def save_notes():
            with open('notes.json', 'w') as file:
                json.dump(notes, file)

        def add_note(title, text):
            global notes
            notes[title] = text
            print("Заметка успешно добавлена!")

        def display_notes():
            update_notes()
            if len(notes) == 0:
                print("Заметок пока нет")
            else:
                for title, text in notes.items():
                    print(f"{title}: {text}")

        def delete_note(a):
            if a in notes.keys():
                del notes[a]

        def main():
            while True:
                print('1 - Добавить заметку')
                print('2 - Посмотреть все заметки')
                print('3 - Удалить заметку')
                print('4 - Выйти')
                choice = input('Выбери число от 1 до 4: ')
                if choice == '1':
                    note_title = input("Введите название заметки: ")
                    note_text = input("Введите текст заметки: ")
                    add_note(note_title, note_text)
                    save_notes()
                elif choice == '2':
                    display_notes()
                elif choice == '3':
                    update_notes()
                    note = input('Напишы название заметки которую хочеш удалить: ')
                    delete_note(note)
                    save_notes()
                elif choice == '4':
                    break
                else:
                    print('Неверная команда, попробуй ещё раз!')
        main()
    elif user3 == 11:
        words = ["python", "программирование", "игра", "компьютер", "разработка", 'roblox', 'файл', "тикток", "музыка",
                 "школа", "дом"]
        secret_word = random.choice(words)
        guessed_word = "_" * len(secret_word)
        attempts = 6
        print("Добро пожаловать в игру 'Угадай слово'!")
        print("Вы должны угадать слово. У вас есть", attempts, "попыток.")
        print("Слово:", guessed_word)
        while attempts > 0 and "_" in guessed_word:
            guess = input("Введите букву: ").lower()

            if len(guess) != 1 or not guess.isalpha():
                print("Пожалуйста, введите одну букву!")
                continue

            if guess in secret_word:
                new_guessed_word = ""
                for i in range(len(secret_word)):
                    if secret_word[i] == guess:
                        new_guessed_word += guess
                    else:
                        new_guessed_word += guessed_word[i]
                guessed_word = new_guessed_word
                print("Правильно! Слово:", guessed_word)

            else:
                attempts -= 1
                print(f"Неправильно! У вас осталось попыток: {attempts}")
                print("Слово:", guessed_word)

        if "_" not in guessed_word:
            print("Поздравляем! Вы угадали слово:", secret_word)
        else:
            print("Вы проиграли! Загаданное слово было:", secret_word)

    elif user3 == 0:
        print('Пока! Еще увидимся!')
        break