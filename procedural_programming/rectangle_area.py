def area(length, width):
    return length * width


def main():
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    result = area(length, width)
    print(f"The area of the rectangle is: {result}")

if __name__ == "__main__":
    main()