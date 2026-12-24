check_odd = lambda a: True if a % 2 != 0 else False


def main():
    value = int(input("Enter a number: "))
    if check_odd(value):
        print(f"{value} is odd.")
    else:
        print(f"{value} is not odd.")

if __name__ == "__main__":
    main()