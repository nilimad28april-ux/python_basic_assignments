def check_prime(no):
    flag = True
    for i in range(2,no):
        if no%i == 0:
            flag = False
    return flag


def main():
    value = int(input("Enter Number :"))
    result = check_prime(value)
    if result:
        print(f"Number {value} is Prime")
    else:
        print(f"Number {value} is Not Prime")

if __name__ == "__main__":
    main()