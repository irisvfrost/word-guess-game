# word_guess.py
# A simple word guessing game (Hangman-lite) using basic Python logic + input.

import random

WORDS = [
    "python", "variable", "function", "integer", "string",
    "github", "package", "loop", "boolean", "compile"
]

def pick_word(words: list[str]) -> str:
    return random.choice(words).lower()

def display_progress(secret: str, guessed: set[str]) -> str:
    return " ".join([ch if ch in guessed else "_" for ch in secret])

def is_win(secret: str, guessed: set[str]) -> bool:
    return all(ch in guessed for ch in secret)

def get_guess(already_guessed: set[str]) -> str:
    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).")
            continue

        if guess in already_guessed:
            print("You already guessed that letter.")
            continue

        return guess

def play_game() -> None:
    secret = pick_word(WORDS)
    guessed: set[str] = set()
    wrong: set[str] = set()
    max_wrong = 6

    print("Welcome to Word Guess (Hangman-lite)!")

    while True:
        print("\nWord: ", display_progress(secret, guessed))
        print(
            f"Wrong guesses ({len(wrong)}/{max_wrong}): ",
            " ".join(sorted(wrong)) if wrong else "(none)"
        )

        guess = get_guess(guessed | wrong)

        if guess in secret:
            guessed.add(guess)
            print("✅ Correct!")
        else:
            wrong.add(guess)
            print("❌ Not in the word.")

        if is_win(secret, guessed):
            print("\n🎉 You win!")
            print(f"The word was: {secret}")
            break

        if len(wrong) >= max_wrong:
            print("\n💀 Game over!")
            print(f"The word was: {secret}")
            break

def main() -> None:
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            return

if __name__ == "__main__":
    main()