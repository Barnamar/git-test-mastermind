import backend
import frontend

word_length = 5
round_won = 0
rounds = 0

good_word = backend.generate_word(word_length)
print("== GRA - ZGADNIJ SŁOWO - 6 PRÓB - 5 LITER ==")

while round_won != 1 and rounds < 5:
    guess = frontend.read_word(word_length)
    colored_word, round_won = backend.examin_guess(good_word, guess)
    frontend.print_colored(colored_word)
    rounds+=1
    
if round_won == 1:
    print("You won")
else:
    print("You lost")
    