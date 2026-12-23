import arithmatic_operations


def main():
    value1 = int(input("Enter First Number :"))
    value2 = int(input("Enter Second Number :"))

    result = arithmatic_operations.add(value1, value2)
    print("Addition is :",result)

    result = arithmatic_operations.sub(value1, value2)
    print("Substraction is :",result)

    result = arithmatic_operations.mul(value1, value2)
    print("multiplication is :",result)

    result = arithmatic_operations.div(value1, value2)
    print("dicision is :",result)


if __name__ == "__main__":
    main()
