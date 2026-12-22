def even_up_to(no):
    even_nos = []
    for i in range(no+1):
        if(i % 2 == 0):
            even_nos.append(i)
    return even_nos


def main():
    value = int(input("Enter a Number : "))
    result = even_up_to(value)
    print(f"Even numbers up to {value} is : {result}")


if __name__ == "__main__":
    main()