import backend
import frontend

word_length = 4
max_rounds = 6
round_won = 0
rounds = 0

good_word = backend.generate_word(word_length)
print(
f"""
== GRA MASTERMIND - ZGADNIJ SŁOWO ==\n\
        == {max_rounds} PRÓB - {word_length} ZNAKI ==
""")

while round_won != 1 and rounds < 5:
    guess = frontend.read_word(word_length)
    colored_word, round_won = backend.examin_guess(good_word, guess)
    frontend.print_colored(colored_word)
    rounds+=1
    
if round_won == 1:
    print(f"Zwycięstwo! Udało Ci się zgadnąć, wylosowane słowo to {good_word}")
else:
    print(f"Niestety, nie udało Ci się zgadnąć, wylosowane słowo to {good_word}")
    