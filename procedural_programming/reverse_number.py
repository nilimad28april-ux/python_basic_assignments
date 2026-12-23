def reverse(num):
    rev_num = 0
    while num > 0:
        rem = num%10
        rev_num = rev_num*10 + rem
        num = int(num/10)

    return rev_num

def main():
    value = int(input("Enter a Number :"))
    result = reverse(value)
    print("Reverse number is :",result)


if __name__ == "__main__":
    main()