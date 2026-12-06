import msvcrt

color_codes = {
"Black"	:"\033[40m",
"red" :"\033[41m",
"green"	:"\033[42m",
"yellow"	:"\033[43m",
"Blue"	:"\033[44m",
"Magenta"	:"\033[45m",
"Cyan"	:"\033[46m",
"White"	:"\033[47m",
"reset" : "\033[0m"
}

def read_word(word_length):
    guess = ""
    chars = 0
    while chars < word_length:
        char_1 = msvcrt.getwch()
        # ctrl + c
        if char_1 == "\x03":
            raise KeyboardInterrupt
        # backspace
        if char_1 == "\x08" and chars > 0:
            print("\b \b", end="", flush=True)
            chars-=1
            guess = guess[:chars]
        # litera/cyfra
        if char_1.isalpha():
            char_1 = char_1.upper()
            chars+=1
            guess += char_1
            print(f"{char_1}", end="", flush=True)
    print("")
    return guess

def print_colored(colored_word):
    for char in colored_word:
        print(f"{color_codes[char[1]]}{char[0]}{color_codes['reset']}", end = '')
    print()
