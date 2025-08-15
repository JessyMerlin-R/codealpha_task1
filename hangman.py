import random
word_list = ["jackfruit","banana","orange","strawberry","pineapple"]
chosen_word = random.choice(word_list)
display = []
for _ in chosen_word:
    display.append("_")
lives = 6
guessed_letters = []
while lives > 0 and "_" in display:
    print("\n" + " ".join(display))
    print(f"lives remaining:{lives}")
    print(f"guessed letters:{','.join(guessed_letters)}")
    guess = input("guess a letter:").lower()
    if len(guess) != 1:
        print("Invalid input.Please enter a single letter only")
        continue
    if guess in guessed_letters:
        print("You have already guessed that letter.Please try a new one")
        continue
    guessed_letters.append(guess)
    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display[i] = guess
        print("correct!")
    else:
        lives -= 1
        print("Incorrect guess!")
if "_" not in display:
    print("\n" + " ".join(display))
    print("Congrats.You won!")
    print(f"the word was:{chosen_word}")
else:
    print("\n" + " ".join(display))
    print("you have run out of lives.")
    print(f"the word was:{chosen_word}")
