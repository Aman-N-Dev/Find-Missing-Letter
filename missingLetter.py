def find_missing_letter(chars):
    first = ord(chars[0])
    last = ord(chars[-1])
    returnLetter = ""
    for letter in range(first,last):
        if chr(letter) in chars:
            pass
        else:
            returnLetter = chr(letter)
            break
    
    return returnLetter

print(find_missing_letter(['O','Q','R','S']))


