from random import randint
from json import load, dump
from os import system, makedirs
from os.path import exists, getsize
from getpass import getuser

system("")

base_words = [
    "АРБУЗ", "КИНЗА", "СЛОВО", "ПАРУС", "КОШКА", "ПИРОГ",
    "БАНАН", "ЛИМОН", "САХАР", "ВЕТЕР", "ГОРОД", "ЗАБОР",
    "ЛАМПА", "ПЕСОК", "ТРАВА", "ЦВЕТЫ"
]

GREEN = '\033[92m'
YELLOW = '\033[93m'
GREY = '\033[90m'
RESET = '\033[0m'

max_attempt = 6

data_folder = 'data'

records_file = f'{data_folder}/records.json'
words_file = f'{data_folder}/words.json'

file_encoding = 'utf-8'

def process_guess(guess: str, word: str) -> str:
    result = []
    for char in guess:
        result.append(f"{GREY}{char}{RESET}")

    used = []
    for i in range(len(guess)):
        used.append(False)

    for i in range(len(guess)):
        if guess[i] == word[i]:
            result[i] = f"{GREEN}{guess[i]}{RESET}"
            used[i] = True

    for i in range(len(guess)):
        if result[i] == f"{GREY}{guess[i]}{RESET}":
            for j in range(len(word)):
                if used[j] == False and word[j] == guess[i]:
                    result[i] = f"{YELLOW}{guess[i]}{RESET}"
                    used[j] = True
                    break

    return "".join(result)

def main():
    makedirs(data_folder, exist_ok=True)

    words = []

    try:
        with open(words_file, 'r', encoding=file_encoding) as file:
            words = load(file)
    except Exception:
        with open(words_file, 'w', encoding=file_encoding) as file:
            dump(base_words, file, indent=4, ensure_ascii=False)
            words = base_words

    word = words[randint(0, len(words) - 1)]
    attempt = 1
    while attempt <= max_attempt:
        user_input = input(f"Попытка {attempt} из {max_attempt}. Введите слово: ")
        user_input = user_input.upper().strip()[:5]

        result = process_guess(user_input, word)

        if user_input == word:
            attempt_word = "попыток"
            if attempt == 1:
                attempt_word = "попытку"
            elif attempt in (2, 3, 4):
                attempt_word = "попытки"
            print(f"Угадал! Слово было {word}. Ты справился за {attempt} {attempt_word}!")

            current_user = getuser()

            all_attempts = attempt

            if exists(records_file) and getsize(records_file) > 0:
                with (open(records_file, "r", encoding=file_encoding) as file):
                    records = load(file)
                    if current_user in records.keys():
                        if word in records[current_user].keys():
                            if "all_time_attempts" in records[current_user][word].keys():
                                all_attempts = records[current_user][word]["all_time_attempts"] + attempt
            else:
                records = {}

            records.setdefault(current_user, {})[word] = {
                "attempts": attempt,
                "all_time_attempts": all_attempts
            }

            with open(records_file, "w", encoding=file_encoding) as file:
                dump(records, file, indent=4, ensure_ascii=False)

            break

        print(result)
        attempt += 1
        print()

    if attempt == max_attempt:
        print(f"Не угадал! Слово было {word}!")

    input("Нажмите Enter, чтобы выйти...")

if __name__ == "__main__":
    main()