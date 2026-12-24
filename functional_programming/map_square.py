def main():
    elements = int(input("Enter the number of elements: "))
    numbers = []
    for _ in range(elements):
        num = int(input("Enter a number: "))
        numbers.append(num)

    square_list = list(map(lambda a:a*a, numbers))
    print(f"The squares of the entered numbers are: {square_list}") 

if __name__ == "__main__":
    main()