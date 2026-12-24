from functools import reduce

def main():
    elements = int(input("Enter number of elements : "))
    numbers = []
    for _ in range(elements):
        num = int(input("Enter a number :"))
        numbers.append(num)

    print(" Numbers list is :",numbers)
    maximum = reduce(lambda a,b: a if a>b else b, numbers)
    print("Maximum among : ", maximum)


if __name__ == "__main__":
    main()