import random
import os

dir_home = os.path.dirname(os.path.abspath(__file__))
path_words = os.path.join(dir_home,"Data", "words.txt")


def load_words(filepath):
    with open(filepath , "r") as wordfile:
        words = wordfile.readlines()
        strip_words = [word.strip() for word in words]
    return strip_words
wordlist=load_words(path_words)

def choose_word(wordlist):
    return random.choice(wordlist)
chosen_word = choose_word(wordlist)
print("The chosen word consists of", len(chosen_word), "letters.")

def user_guess(chosen_word):
    word_interface = ["_"] * len(chosen_word)
    word_letters = list(chosen_word)
    lives=8
    guessed_letters = []
    while word_interface.count("_") > 0:
        print("The word is: ", ''.join(word_interface))
        guess = input("Please enter a letter: ").lower()
        if len(guess) != 1 or guess.isalpha()==False:
            print("Invalid input. Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You have already guessed that letter.")
            print("You have", lives, "lives left.")
            continue
        else:
            guessed_letters.append(guess)
        if guess in word_letters:
            indexes=[]
            for i in range(len(word_letters)):
                if word_letters[i] == guess:
                    indexes.append(i)
            for index in indexes:
                word_interface[index] = guess
            print("Good guess! The letter", guess, "is in the word.")
        else:
            print("Sorry, the letter", guess, "is not in the word.")
            lives -= 1
            print("You have", lives, "lives left.")
        if lives == 0:
            return "You have run out of lives. The word was: " + chosen_word
    if word_interface.count("_") == 0:
        return "Congratulations! You have guessed the word: " + chosen_word

print(user_guess(chosen_word))
