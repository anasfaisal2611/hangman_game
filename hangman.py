import random

class HangmanGame:
    def __init__(self, words):
        self.words = words
        self.word = random.choice(words)
        self.guessed_letters = ['_' for _ in self.word]
        self.used_letters = set()
        self.score = 0

    def display_state(self):
        print("\nWord: ", ' '.join(self.guessed_letters))
        print("Used letters:", ' '.join(sorted(self.used_letters)))
        print("Score:", self.score)

    def guess_letter(self, letter):
        letter = letter.lower()

        if not letter.isalpha() or len(letter) != 1:
            print(" Invalid input. Enter a single alphabet letter.")
            return

        if letter in self.used_letters:
            print(" You already guessed that letter.")
            self.score -= 1
            return

        self.used_letters.add(letter)

        if letter in self.word:
            print(" Correct guess!")
            for idx, char in enumerate(self.word):
                if char == letter:
                    self.guessed_letters[idx] = letter
            self.score += 1
        else:
            print(" Incorrect guess.")
            self.score -= 1

    def is_finished(self):
        return '_' not in self.guessed_letters
    def play(self):
        print(" Welcome to OOP Hangman!\n")
        while not self.is_finished():
            self.display_state()
            user_input = input("Enter a letter (or type 'quit' to exit): ").strip().lower()
            if user_input == 'quit':
                print("\nGame exited. Final score:", self.score)
                print("The word was:", self.word)
                return
            self.guess_letter(user_input)

        print("\n Congratulations! You guessed the word:", self.word)
        print("Final Score:", self.score)
if __name__ == "__main__":
    word_list = ["apple", "python", "hangman", "guitar", "coding"]
    game = HangmanGame(word_list)
    game.play()
