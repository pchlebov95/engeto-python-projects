import random
import time

game_stats = []
dash = "-" * 47


def generate_secret_number() -> str:
    """Generates a unique 4-digit secret number as a string."""
    numbs = "0123456789"
    secret_numb = random.sample(numbs, 4)

    # Secret number must not start with 0, regenerate if it does
    while secret_numb[0] == "0":
        secret_numb = random.sample(numbs, 4)

    return "".join(secret_numb)



def is_valid_guess(user_guess: str) -> bool:
    """Validates if the user's guess meets all the game rules."""
    if len(user_guess) != 4:
        print("Invalid length: You must enter 4 digits.")
        print(dash)
        return False

    if not user_guess.isdigit():
        print("Invalid number: You must enter only digits.")
        print(dash)
        return False

    if user_guess[0] == "0":
        print("Invalid number: Digit must not start with 0.")
        print(dash)
        return False

    # A set removes duplicate characters. If the length changes, digits were repeated.
    if len(user_guess) > len(set(user_guess)):
        print("Invalid number: The digits must not repeat.")
        print(dash)
        return False

    return True



def count_bulls_and_cows(user_guess: str, secret_numb: str) -> tuple:
    """Counts the number of bulls (right digit, right place) and cows (right digit, wrong place)."""
    bulls = 0
    cows = 0
    for i in range(4):
        if user_guess[i] == secret_numb[i]:
            bulls += 1
        elif user_guess[i] in secret_numb:
            cows += 1

    return bulls, cows


while True:
    secret_numb = generate_secret_number()
    print(f"\nHi there! \n{dash} \nI've generated a random 4 digit number for you.\nLet's play a bulls and cows game.\n{dash}\nEnter a number:\n{dash}")
    guesses = 0

    start_time = time.time()


    while True:
        user_guess = input(">>> ")


        if not is_valid_guess(user_guess):
            continue


        guesses += 1


        bulls, cows = count_bulls_and_cows(user_guess, secret_numb)


        if bulls == 1:
            bull_word = "bull"
        else:
            bull_word = "bulls"

        if cows == 1:
            cow_word = "cow"
        else:
            cow_word = "cows"


        print(f"{bulls} {bull_word}, {cows} {cow_word}\n{dash}")


        if bulls == 4:
            end_time = time.time()
            total_time = round(end_time - start_time)
            print(f"Correct, you've guessed the right number\nin {guesses} guesses!\n{dash}\nThat's amazing!")
            print(f"Total time: {total_time} seconds")
            game_stats.append(guesses)
            break

    repeat_game = input("Do you want to play again? (yes/no): ")
    if repeat_game == "no":
        print(f"Game over. Total games played: {len(game_stats)}")
        print(f"Your guesses history: {game_stats}")
        break