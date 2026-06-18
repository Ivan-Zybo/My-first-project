import random
words = ["python", "программирование", "игра", "компьютер", "разработка", 'roblox', 'файл', "тикток", "музыка", "школа", "дом"]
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