def main():
    elements  =  int(input("Enter no of elements :"))
    string_list = []

    for _ in range(elements):
        value = input("Enter string :")
        string_list.append(value)

    print(string_list)

    flist = list(filter(lambda x:len(x)>5, string_list))

    print("string which is greter than length of 5 : ", flist)


if __name__ == "__main__":
    main()
