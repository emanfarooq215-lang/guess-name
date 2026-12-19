import random

DIFFICULTIES = {
    "easy":   {"max_num": 100,   "attempts": 10},
    "medium": {"max_num": 1000,  "attempts": 12},
    "hard":   {"max_num": 10000, "attempts": 14},
}

def play_guess_game(difficulty: str = "hard"):
    level = difficulty.lower()
    if level not in DIFFICULTIES:
        raise ValueError(f"Unknown difficulty '{difficulty}'. Choose from: {', '.join(DIFFICULTIES)}")

    max_num = DIFFICULTIES[level]["max_num"]
    attempts_left = DIFFICULTIES[level]["attempts"]
    secret = random.randint(1, max_num)

    print(f"Guess a number between 1 and {max_num} ({level.capitalize()} mode). You have {attempts_left} attempts.")

    while attempts_left > 0:
        try:
            guess = int(input(f"[{attempts_left} left] Your guess: "))
        except ValueError:
            print("Enter a valid integer.")
            continue

        attempts_left -= 1

        if guess == secret:
            print(f"Correct! The number was {secret}.")
            return
        elif guess < secret:
            print("Too low.")
        else:
            print("Too high.")

    print(f"Out of attempts! The number was {secret}.")

if __name__ == "__main__":
    choice = input("Choose difficulty (easy / medium / hard): ").strip() or "hard"
    play_guess_game(choice)
