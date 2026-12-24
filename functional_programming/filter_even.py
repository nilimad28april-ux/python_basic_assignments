def main():
    elements = int(input("Enter the number of elements: "))
    numbers = []
    for _ in range(elements):
        num = int(input("Enter a number: "))
        numbers.append(num)

    even_numbers = list(filter(lambda x:x%2==0, numbers))
    print(f"The even numbers are: {even_numbers}")

if __name__ == "__main__":
    main()