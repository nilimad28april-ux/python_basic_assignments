def main():
    elements = int(input("Enter Number of elements :"))
    numbers = []
    for _ in range(elements):
        num = int(input())
        numbers.append(num)
    print("Number list :",numbers)

    div_list = list(filter(lambda x: x%3==0 and x%5==0, numbers))
    print("Numbers who are divisible by 3 and 5 :",div_list)


if __name__ == "__main__":
    main()