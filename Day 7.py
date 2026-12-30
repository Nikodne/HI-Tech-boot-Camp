#################day 7 HANGMAN################
# step 1
# word_list = ["aardvark", "baboon", "camel"]
# import random

# chosen_word = random.choice(word_list)

# guess = input("Guess a letter: ").lower()

# for letter in chosen_word:
#     if letter == guess:
#         print("Correct!")
#     else:
#         print("Incorrect!")
# print(f"The word is: {chosen_word}")



#Step 2

# import random

# word_list = ["aardvark", "baboon", "camel"]
# chosen_word = random.choice(word_list)
# display = []
# word_length = len(chosen_word)
# for _ in range(word_length):
#     display += "_"

# guess = input("Guess a letter: ").lower()

# for position in range(word_length):
#     letter = chosen_word[position]
#     if letter == guess:
#         display[position] = letter

# print(display)


# Step 3:
# Checking if the player won.


# import random
# word_list = ["aardvark", "baboon", "camel"]
# chosen_word = random.choice(word_list)
# word_length = len(chosen_word)


# print(f'Pssst, the solution is {chosen_word}.')


# display = []
# for _ in range(word_length):
#     display += "_"


# end_of_game = False

# while not end_of_game:
#     guess = input("Guess a letter: ").lower()

#     for position in range(word_length):
#         letter = chosen_word[position]
        
#         if letter == guess:
#             display[position] = letter

#     print(display)

#     if "_" not in display:
#         end_of_game = True
#         print("You win.")


# Step 4:
# Keeping track of the player’s lives.

# import random

# stages = ['''
#   +---+
#   |   |
#   O   |
#  /|\  |
#  / \  |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|\  |
#  /    |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|\  |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|   |
#       |
#       |
# =========''', '''
#   +---+
#   |   |
#   O   |
#   |   |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#       |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#       |
#       |
#       |
#       |
# =========
# ''']

# end_of_game = False
# word_list = ["ardvark", "baboon", "camel"]
# chosen_word = random.choice(word_list)
# word_length = len(chosen_word)

# lives = 6


# display = []
# for _ in range(word_length):
#     display += "_"

# while not end_of_game:
#     guess = input("Guess a letter: ").lower()

    
#     for position in range(word_length):
#         letter = chosen_word[position]
#         if letter == guess:
#             display[position] = letter


#     if guess not in chosen_word:
#         lives -= 1
#         if lives == 0:
#             end_of_game = True
#             print("You lose.")

#     print(f"{' '.join(display)}")

    
#     if "_" not in display:
#         end_of_game = True
#         print("You win.")

#     print(stages[lives])


# Step 5:
# Improving the UX: Adding ASCII Art and the UI.

import random
stages = ['''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']
# from hangman_words import word_list
#which is below
word_list = [
    "python",
    "terminal",
    "keyboard",
    "lantern",
    "compass",
    "glacier",
    "volcano",
    "whisper",
    "pyramid",
    "horizon",
    "mystery",
    "phantom",
    "journey",
    "crystal",
    "thunder",
    "orchard",
    "captain",
    "library",
    "diamond",
    "eclipse",
]


chosen_word = random.choice(word_list)
word_length = len(chosen_word)

end_of_game = False
lives = 6


# from hangman_art import logo
#which is below
logo = r"""
    __  __   ___     _   __   ______     __  ___    ___     _   __
   / / / /  /   |   / | / /  / ____/    /  |/  /   /   |   / | / /
  / /_/ /  / /| |  /  |/ /  / / __     / /|_/ /   / /| |  /  |/ / 
 / __  /  / ___ | / /|  /  / /_/ /    / /  / /   / ___ | / /|  /  
/_/ /_/  /_/  |_|/_/ |_/   \____/    /_/  /_/   /_/  |_|/_/ |_/   
"""

print(logo)

display = []
for _ in range(word_length):
    display += "_"

while not end_of_game:
    guess = input("Guess a letter: ").lower()
    

   
    if guess in display:
        print(f"You've already guessed {guess}")

    
    for position in range(word_length):
        letter = chosen_word[position]
        
        if letter == guess:
            display[position] = letter


    if guess not in chosen_word:
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        
        lives -= 1
        if lives == 0:
            end_of_game = True
            print(f"YOU LOSE! The chosen word was {chosen_word}")


    print(f"{' '.join(display)}")


    if "_" not in display:
        end_of_game = True
        print("You win.")

    
    print(stages[lives])