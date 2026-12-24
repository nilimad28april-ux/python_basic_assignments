from functools import reduce

def main():
    elements = int(input("Enter Number of elements :"))
    numbers = []
    for _ in range(elements):
        num = int(input())
        numbers.append(num)
    print("Number list :",numbers)

    product = reduce(lambda x, y : x*y , numbers)
    print("Product of elements in the list : ",product)


if __name__ == "__main__":
    main()