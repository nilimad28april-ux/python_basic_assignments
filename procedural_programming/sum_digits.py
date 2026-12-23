def sum_digits(no):
    sum = 0 
    while no>0:
        sum = sum + no%10
        no = int(no/10)
    return sum


def main():
    value = int(input("Enter a Number :"))
    result = sum_digits(value)
    print("Sum of digits :", result )


if __name__ == "__main__":
    main()