import random
import time


NUMBER_OF_DIGITS = 4
DASH = "-" * 47


def generate_secret_number() -> str:
    """
    Generates a unique 4-digit secret number as a string.
    """
    digits = "0123456789"
    secret_number = random.sample(digits, NUMBER_OF_DIGITS)

    while secret_number[0] == "0":
        secret_number = random.sample(digits, NUMBER_OF_DIGITS)

    return "".join(secret_number)


def print_invalid_message(message: str) -> None:
    """
    Prints an error message followed by a dash separator.
    """
    print(message)
    print(DASH)


def is_valid_guess(user_guess: str) -> bool:
    """
    Validates if the user's guess meets all the game rules.
    """
    if len(user_guess) != NUMBER_OF_DIGITS:
        print_invalid_message(f"Invalid length: You must enter {NUMBER_OF_DIGITS} digits.")
        return False

    if not user_guess.isdigit():
        print_invalid_message("Invalid number: You must enter only digits.")
        return False

    if user_guess[0] == "0":
        print_invalid_message("Invalid number: Digit must not start with 0.")
        return False

    if len(user_guess) > len(set(user_guess)):
        print_invalid_message("Invalid number: The digits must not repeat.")
        return False

    return True


def count_bulls_and_cows(user_guess: str, secret_number: str) -> tuple:
    """
    Counts the number of bulls and cows.
    """

    bulls = 0
    cows = 0
    for i in range(NUMBER_OF_DIGITS):
        if user_guess[i] == secret_number[i]:
            bulls += 1
        elif user_guess[i] in secret_number:
            cows += 1

    return bulls, cows


def format_plural(count: int, word: str) -> str:
    """
    Returns the correct singular or plural form of a word.
    """
    if count == 1:
        return word
    else:
        return f"{word}s"


def main() -> None:
    """ 
    Main function to run the Bulls and Cows game loop with statistics.
    """

    game_stats = []

    while True:
        secret_number = generate_secret_number()


        print(
            f"\nHi there!\n{DASH}\n"
            f"I've generated a random {NUMBER_OF_DIGITS} digit number for you.\n"
            f"Let's play a bulls and cows game.\n{DASH}\n"
            f"Enter a number:\n{DASH}"
        )


        guesses = 0
        start_time = time.time()


        while True:
            user_guess = input(">>> ")


            if not is_valid_guess(user_guess):
                continue


            guesses += 1
            bulls, cows = count_bulls_and_cows(user_guess, secret_number)

            bull_word = format_plural(bulls, "bull")
            cow_word = format_plural(cows, "cow")

            print(f"{bulls} {bull_word}, {cows} {cow_word}\n{DASH}")

            if bulls == NUMBER_OF_DIGITS:
                end_time = time.time()
                total_time = round(end_time - start_time)
                print(
                    f"Correct, you've guessed the right number\n"
                    f"in {guesses} guesses!\n{DASH}\nThat's amazing!"
                )
                print(f"Total time: {total_time} seconds")
                game_stats.append(guesses)
                break


        repeat_game = input("Do you want to play again? (yes/no): ").lower()
        if repeat_game != "yes":
            print(f"Game over. Total games played: {len(game_stats)}")
            print(f"Your guesses history: {game_stats}")
            break


if __name__ == "__main__":
    main()