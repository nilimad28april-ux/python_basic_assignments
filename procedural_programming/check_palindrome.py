def check_palindrome(num):
    rev_num = 0
    while num > 0:
        rem = num%10
        rev_num = rev_num*10 + rem
        num = int(num/10)
    return rev_num

def main():
    value = int(input("Enter a Number :"))
    result = check_palindrome(value)
    if result == value:
        print("Number is Palindrome")
    else:
        print("Number is Not Palindrome")


if __name__ == "__main__":
    main()
    