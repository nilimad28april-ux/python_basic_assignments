cube = lambda a : a*a*a

def main():
    value = int(input("Enter a number: "))
    result = cube(value)
    print(f"The cube of {value} is : {result}")


if __name__ == "__main__":
    main()
