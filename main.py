import random
import string

DEFAULT_SEPARATOR_LENGTH = 40  # Default output separator length
SECRET_NUMBER_LENGTH = 4  # Number of digits in the secret number


def generate_secret_number(num_length: int = SECRET_NUMBER_LENGTH) -> str:
    """Generate a secret number with unique digits for Bulls and Cows.

    The number has the given length, does not start with zero, and all digits
    are unique.
    """
    digits = string.digits  # Allowed digits
    # Getting the first digit
    first_digit = random.choice(digits[1:])
    result = first_digit

    if len(result) >= num_length:
        return result

    # Getting the next digits
    remaining_digits = digits.replace(first_digit, "")
    next_digits = random.sample(remaining_digits, num_length - 1)

    result += "".join(next_digits)
    return result


def validate_input(user_input: str) -> bool:
    """Validate the player's guess for the Bulls & Cows game.

    Conditions:
      - must contain only digits
      - must be exactly SECRET_NUMBER_LENGTH long
      - must not begin with zero
      - all digits must be unique

    Returns:
        True if the guess meets all rules, otherwise False.
    """
    # check only digits
    if not user_input.isdecimal():
        print("Please enter only digits.")
        return False

    # check length
    if len(user_input) != SECRET_NUMBER_LENGTH:
        print(f"The guess must be {SECRET_NUMBER_LENGTH} digits long.")
        return False

    # check leading zero
    if user_input[0] == "0":
        print("The guess cannot start with zero.")
        return False

    # check uniqueness
    if len(set(user_input)) < len(user_input):
        print("Digits must not repeat.")
        return False

    return True


def check_attempt(secret: str, guess: str) -> bool:
    """Compare the guess with the secret number in Bulls & Cows.

    A 'bull' = correct digit in the correct position.
    A 'cow'  = correct digit in the wrong position.

    Prints the feedback for the attempt.

    Returns:
        True if the guess is identical to the secret number,
        otherwise False.
    """
    bulls = sum(s == g for s, g in zip(secret, guess))
    # Count cows (digits in both numbers but different position)
    common_digits = set(secret) & set(guess)
    cows = len(common_digits) - bulls

    if not secret == guess:
        print(f"{bulls} {"bull" if bulls == 1 else "bulls"}, ",
              f"{cows} {"cow" if cows == 1 else "cows"}")
        return False

    return True


def show_separator(length: int = DEFAULT_SEPARATOR_LENGTH) -> None:
    """Print a horizontal separator line of the given length."""
    print("-" * length)


def main():
    """Execute the main game loop for Bulls and Cows."""
    # Introduction
    print("Hi there!")
    show_separator()
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")

    # Starting the game
    secret = generate_secret_number()
    number_of_attempts = 0
    show_separator()
    print("Enter a number:")

    # Game loop
    running = True
    while running:
        show_separator()
        guess = input(">>> ")

        # Skip invalid inputs without counting an attempt
        if not validate_input(guess):
            continue

        number_of_attempts += 1
        if check_attempt(secret, guess):
            running = False  # Ending the loop

    # Ending the game
    print("Correct, you've guessed the right number in", number_of_attempts,
          "guesses!")
    show_separator()
    print("That's amazing!")


if __name__ == "__main__":
    main()
