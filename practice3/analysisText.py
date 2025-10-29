import string
from collections import Counter

def analyze_text(text):

    vowels = set('aeiouAEIOUаеёиоуыэюяАЕЁИОУЫЭЮЯ')

    vowel_count = 0
    consonant_count = 0
    space_count = 0

    all_chars = []

    for char in text:
        if char in vowels:
            vowel_count += 1
        elif char.isalpha():
            consonant_count += 1
        elif char == ' ':
            space_count += 1
        if char != ' ':
            all_chars.append(char)

    char_counter = Counter(all_chars)
    top3 = char_counter.most_common(3)

    word_count = len(text.split())

    print(f"Количество гласных символов: {vowel_count}")
    print(f"Количество согласных символов: {consonant_count}")
    print(f"Количество пробелов: {space_count}")
    print(f"Количество слов: {word_count}")
    print("Топ-3 самых часто встречающихся символов:")
    for i, (char, count) in enumerate(top3, 1):
        print(f"  {i}. '{char}' — {count} раз(а)")

user_input = input("Введите строку текста: ")
analyze_text(user_input)