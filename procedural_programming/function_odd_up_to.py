def odd_up_to(no):
    odd_nos = []
    for i in range(no+1):
        if(i % 2 == 1):
            odd_nos.append(i)
    return odd_nos


def main():
    value = int(input("Enter a Number : "))
    result = odd_up_to(value)
    print(f"odd numbers up to {value} is : {result}")


if __name__ == "__main__":
    main()