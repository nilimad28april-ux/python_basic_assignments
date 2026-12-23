def upto_numbers(num):
    seq_list = []
    for i in range(1, num+1):
        seq_list.append(i)
    return seq_list


def main():
    value = int(input("Enter a Number :"))
    result = upto_numbers(value)
    print("Sequence of list up to entered number is :")
    for i in result:
        print(i, end=" ")


if __name__ == "__main__":
    main()