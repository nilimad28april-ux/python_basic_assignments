from functools import reduce

def main():
    elements = int(input("Enter Number of elements :"))
    numbers = []
    for _ in range(elements):
        num = int(input())
        numbers.append(num)
    print("Number list :",numbers)

    even_numbers = list(filter(lambda x: x%2==0 , numbers))
    even_count = len(even_numbers)

    print("Count of even numbers  : ",even_count)


if __name__ == "__main__":
    main()