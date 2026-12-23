def main():
    num = int(input("Enter a number to convert to binary: "))
    binary_number = bin(num)[2:]  # Convert to binary and remove the '0b' prefix
    print(f"The binary representation of {num} is: {binary_number}")

if __name__ == "__main__":
    main()