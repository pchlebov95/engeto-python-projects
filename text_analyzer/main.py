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

REGISTERED_USERS = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

DASH = "-" * 40


def verify_users(name, password):
    if name in REGISTERED_USERS and REGISTERED_USERS[name] == password:
        return True
    else:
        return False


def analyze_text(text):
    valid_text = text.replace(",", "").replace(".", "").split()

    titlecase_words = 0
    uppercase_words = 0
    lowercase_words = 0
    numeric_strings = 0
    numbers_sum = 0
    word_lengths = {}
 
    for word in valid_text:
        if word.isdigit():
            numeric_strings += 1
            numbers_sum += int(word)
        elif word.isupper():
            uppercase_words += 1
        elif word.istitle():
            titlecase_words += 1
        elif word.islower():
            lowercase_words += 1

        length = len(word)
        if length not in word_lengths:
            word_lengths[length] = 1
        else:
            word_lengths[length] += 1

    return {
        "total_words": len(valid_text),
        "titlecase": titlecase_words,
        "uppercase": uppercase_words,
        "lowercase": lowercase_words,
        "numeric": numeric_strings,
        "sum": numbers_sum,
        "lengths": word_lengths
    }


if __name__ == "__main__":
    username = input("username: ")
    password = input("password: ")
    print(DASH)

    if verify_users(username, password):
        print(f"Welcome to the app, {username}\nWe have 3 texts to be analyzed.")
    else:
        print("unregistered user, terminating the program..")
        quit()

    print(DASH)
    text_number = input("Enter a number btw. 1 and 3 to select: ")
    print(DASH)

    if not text_number.isdigit():
        print("This is not a number, terminating the program..")
        quit()

    if not (1 <= int(text_number) <= len(TEXTS)):
        print("Wrong number selection, terminating the program..")
        quit()

    choosing_text = TEXTS[int(text_number) - 1]
    result = analyze_text(choosing_text)

    print(f"There are {result['total_words']} words in the selected text.")
    print(f"There are {result['titlecase']} titlecase words.")
    print(f"There are {result['uppercase']} uppercase words.")
    print(f"There are {result['lowercase']} lowercase words.")
    print(f"There are {result['numeric']} numeric strings.")
    print(f"The sum of all the numbers {result['sum']}")
    print(DASH)

    print(f"{'LEN':>3} | {'OCCURRENCES':<20} | {'NR.'}")
    print(DASH)

    for length in sorted(result["lengths"]):
        count = result["lengths"][length]
        stars = "*" * count
        print(f"{length:>3} | {stars:<20} | {count}")
