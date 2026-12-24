check_even = lambda a: True if a % 2 == 0 else False


def main():
    value = int(input("Enter a number: "))
    if check_even(value):
        print(f"{value} is even.")
    else:
        print(f"{value} is not even.")

if __name__ == "__main__":
    main()