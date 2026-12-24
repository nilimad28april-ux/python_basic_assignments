from functools import reduce

def main():
    elements = int(input("Enter number of elements : "))
    numbers = []
    for _ in range(elements):
        num = int(input("Enter a number :"))
        numbers.append(num)

    print(" Numbers list is :",numbers)
    minimum = reduce(lambda a,b: a if a<b else b, numbers)
    print("Maximum among : ", minimum)


if __name__ == "__main__":
    main()