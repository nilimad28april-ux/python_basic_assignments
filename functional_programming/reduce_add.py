from functools import reduce


def main():
    elements = int(input("Enter number of elements:"))
    num_list = []
    for _ in range(elements):
        num = int(input("Enter a element :"))
        num_list.append(num)

    reduced_amount = reduce(lambda a,b : a+b, num_list)
    print("Addition of all numbers is :",reduced_amount)


if __name__ == "__main__":
    main()