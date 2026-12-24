divisibility = lambda a : a%5 == 0


def main():
    value = int(input("Enter a number: "))
    if divisibility(value):
        print(f"{value} is divisible by 5.")
    else:
        print(f"{value} is not divisible by 5.")

if __name__ == "__main__":
    main()