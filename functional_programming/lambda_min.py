min = lambda a, b: a if a < b else b


def main():
    value1 = int(input("Enter the first number: "))
    value2 = int(input("Enter the second number: "))
    result = min(value1, value2)
    print(f"The minimum of {value1} and {value2} is : {result}")

if __name__ == "__main__":
    main()
