konsonanter = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "z"]
rövarspråk = []
rövarspråk_finished = []
mening = input("Skriv en mening som kommer att översättas till rövarspråket: ")





def översätt(mening):

    current_pos = 0

    for letter in mening:
        rövarspråk.append(letter)
    
    
    for letter in mening:
        if letter in konsonanter:
            rövarspråk_finished.append(letter + "o" + letter)
        else:
            rövarspråk_finished.append(letter)
        current_pos =+ 1

översätt(mening)   
klar_mening = "".join(rövarspråk_finished)
print(klar_mening)