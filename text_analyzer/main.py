# Seznam textů k analýze
TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

# Oddělovací čára
dash = "-" * 40

# Registrace uživatelů
registered_users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

# 1. Přihlášení uživatele
username = input("username: ")
password = input("password: ")
print(dash)

# Ověření uživatele a hesla naráz
if username in registered_users and registered_users[username] == password:
    print(f"Welcome to the app, {username}\nWe have 3 texts to be analyzed.")
else:
    print("unregistered user, terminating the program..")
    quit()

print(dash)

# 2. Výběr textu a kontrola vstupu
text_number = input("Enter a number btw. 1 and 3 to select: ")
print(dash)

# Kontrola, zda uživatel zadal pouze číslice
if not text_number.isdigit():
    print("This is not a number, terminating the program..")
    quit()

# Kontrola platného rozsahu vůči počtu dostupných textů
if int(text_number) < 1 or int(text_number) > len(TEXTS):
    print("Wrong number selection, terminating the program..")
    quit()

# Výběr textu z listu (korekce -1 kvůli indexování od nuly)
choosing_text = TEXTS[int(text_number) - 1]

# Odstranění interpunkce a rozřezání textu na slova
words = choosing_text.replace(",", "").replace(".", "").split()

# Příprava počítadel pro statistiky
titlecase_words = 0
uppercase_words = 0
lowercase_words = 0
numeric_strings = 0
numbers_sum = 0

# Slovník pro ukládání četnosti délek slov
word_lengths = {}

# 3. Analýza textu v cyklu
for word in words:
    # Zjištění typu slova a navýšení počítadla
    if word.isdigit():
        numeric_strings += 1
        numbers_sum += int(word)
    elif word.isupper():
        uppercase_words += 1
    elif word.istitle():
        titlecase_words += 1
    elif word.islower():
        lowercase_words += 1

    # Zápis délky aktuálního slova do slovníku
    length = len(word)
    if length not in word_lengths:
        word_lengths[length] = 1
    else:
        word_lengths[length] += 1

# Výpis výsledků analýzy
print(f"There are {len(words)} words in the selected text.")
print(f"There are {titlecase_words} titlecase words.")
print(f"There are {uppercase_words} uppercase words.")
print(f"There are {lowercase_words} lowercase words.")
print(f"There are {numeric_strings} numeric strings.")
print(f"The sum of all the numbers {numbers_sum}")

print(dash)

# 4. Hlavička a tisk sloupcového grafu
print(f"{'LEN':>3} | {'OCCURRENCES':<20} | {'NR.'}")
print(dash)

# Průchod seřazeným slovníkem a tisk zarovnaných řádků grafu
for length in sorted(word_lengths):
    count = word_lengths[length]
    stars = "*" * count
    print(f"{length:>3} | {stars:<20} | {count}")