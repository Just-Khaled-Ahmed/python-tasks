import random
words=("apple","orange","banana","coconut","pineapple")
hangman_arts={0: ("    ",
                  "    ",
                  "    "),
              1: ("  o  ",
                  "    ",
                  "    "),
              2: ("  o  ",
                  "  |  ",
                  "    "),
              3: ("  o  ",
                  " /|  ",
                  "    "),
              4: ("  o  ",
                  " /|\   ",
                  "    "),
              5: ("  o  ",
                  " /|\   ",
                  " /   ",),
              6: ("  o  ",
                  " /|\  ",
                  " / \  ")}
def display_hangman(wrong_guesses):
    print("*********")
    for line in hangman_arts[wrong_guesses]:
        print(line)
    print("*********")
def display_hint(hint):
    print(" ".join(hint))
def display_answer(answer):
    print(" ".join(answer))
def main():
    answer=random.choice(words)
    hint= ["_"] * len(answer)
    wrong_guesses=0
    guessed_letters=set()
    isRunning=True
    while isRunning:
        display_hangman(wrong_guesses)
        display_hint(hint)
        guess=input("Enter a letter: ").lower()
        if guess in guessed_letters:
            print(f"{guess} is already guessed")
            continue
        guessed_letters.add(guess)
        if len(guess)!=1 or not guess.isalpha():
            print("invalid letter")
            continue
        if  guess in answer:
            for i in range(len(answer)):
                if answer[i]==guess:
                    hint[i]=guess
        else:
            wrong_guesses+=1
        if "_" not in hint:
            display_hangman(wrong_guesses)
            display_answer(answer)
            print("YOU WON")
            isRunning=False
        elif wrong_guesses>=len(hangman_arts)-1:
            display_hangman(wrong_guesses)
            display_answer(answer)
            print("YOU LOSE")
            isRunning=False

if __name__=="__main__":
    main()