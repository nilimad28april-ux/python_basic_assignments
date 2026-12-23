def check_vowel(ch):
    if ch=="a" or ch=="i" or ch=="o" or ch=="e" or ch =="u" or ch=="A" or ch=="I" or ch=="O" or ch=="E" or ch =="U":
        return True
    else:
        return False


def main():
    letter = input("Enter a character :")
    if(check_vowel(letter)):
        print("Character is vowel")
    else:
        print("Character is not a vowel")


if __name__ == "__main__":
    main()