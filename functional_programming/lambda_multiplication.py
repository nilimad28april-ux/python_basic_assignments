multiplication = lambda a, b: a*b


def main():
    value1 = int(input("Enter the first number: "))
    value2 = int(input("Enter the second number: "))
    result = multiplication(value1, value2)
    print(f"The multiplication of {value1} and {value2} is : {result}.")


if __name__ == "__main__":
    main()
