addition = lambda a, b: a+b


def main():
    value1 = int(input("Enter the first number: "))
    value2 = int(input("Enter the second number: "))
    result = addition(value1, value2)
    print(f"The sum of {value1} and {value2} is : {result}.")


if __name__ == "__main__":
    main()
