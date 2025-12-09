import random

WORD_LIST_PATH = "words.txt"

def chooseWord(path):
    with open(path, "r") as wordlistfile:
        words = wordlistfile.readlines()
    words = [word.rstrip('\n') for word in words]
    chosenWord = random.choice(words)
    return chosenWord

def checkGuess(guess, word):
    global currentOrder
    global lives
    global totalGuesses
    if guess in word:
        for i in range(len(word)):
            if word[i].lower() == guess:
                currentOrder[i] = guess
    else:
        lives -= 1
        totalGuesses.append(guess)
    print("Lives left: " + str(lives))

def mainloop():
    global currentOrder
    global lives
    global totalGuesses
    
    lives = 6
    totalGuesses = []
    word = chooseWord(WORD_LIST_PATH)
    word = word.lower()
    currentOrder = ["_"] * len(word)
    while lives > 0 and "_" in currentOrder:
        print("Current word: ", " ".join(currentOrder))
        playerGuess = input("Enter a single letter guess: ")
        playerGuess = playerGuess.lower()

        if playerGuess not in totalGuesses:
            checkGuess(playerGuess, word)
        else:
            print("You have already guessed that letter!")
    
    if "_" not in currentOrder:
        print("Congratulations, you've guessed the word!")
        print("The word was: " + word)
    else:
        print("Game over! The word was: " + word)

mainloop()