import random

def generate_word(word_length):
    allowed_chars = [chr(i) for i in range(65, 91)]
    return "".join([allowed_chars[random.randrange(0, 26)] for _ in range(word_length)])

def examin_guess(good_word : str, guessed_word : str):
    check_guess = [[char, "none"] for char in guessed_word]
    mark_good = [[char, 0] for char in good_word]
    correct = 1
    
    for char_1, char_2 in zip(mark_good, check_guess):  
        # find green and red
        if char_1[0] == char_2[0]:
            char_2[1] = 'green'
            char_1[1] = 1
        elif char_2[0] not in good_word:
            correct = 0
            char_2[1] = 'red'
    for char_2 in check_guess:  
        # find yellow
        if [char_2[0], 0] in mark_good and char_2[1] == 'none':
            char_2[1] = 'yellow'    
            idx = mark_good.index([char_2[0], 0])
            mark_good[idx][1] = 1
            correct = 0
        elif [char_2[0], 1] in mark_good and char_2[1] == 'none':
            char_2[1] = 'red'    
            correct = 0
    return check_guess, correct