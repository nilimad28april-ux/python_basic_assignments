max_among = lambda a, b, c: max(a, b, c)


def main():
    value1 = int(input("Enter the first number: "))
    value2 = int(input("Enter the second number: "))
    value3 = int(input("Enter the third number: "))
    result = max_among(value1, value2, value3)
    print(f"The maximum of {value1}, {value2} and {value3} is : {result}.")


if __name__ == "__main__":
    main()
