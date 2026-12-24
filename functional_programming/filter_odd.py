def main():
    elements = int(input("Enter the number of elements: "))
    odd_numbers = []
    for _ in range(elements):
        num = int(input("Enter a number: "))
        odd_numbers.append(num)

    odd_numbers = list(filter(lambda x:x%2!=0, odd_numbers))
    print(f"The odd numbers are: {odd_numbers}")

if __name__ == "__main__":
    main()