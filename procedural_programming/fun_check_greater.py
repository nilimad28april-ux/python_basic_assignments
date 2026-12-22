def check_greater(no1, no2):
    if(no1>no2):
        print(f"{no1} is Greater than {no2}")
    elif(no2>no1):
        print(f"{no2} is Greater than {no1}")
    else:
        print(f"{no1} is Equal to {no2}")


def main():
    value1 = int(input("Enter First Number : "))
    value2 = int(input("Enter Second Number : "))
    check_greater(value1, value2)

if __name__ == "__main__":
    main()
