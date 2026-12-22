def check_divisibility(no):
    if(no%3==0 and no%5==0):
        return True
    else:
        return False

def main():
    value = int(input("Enter a Number : "))
    result = check_divisibility(value)
    if result:
        print(f" {value} is divisible by 3 and 5.")
    else:
        print(f" {value} is not divisible by 3 and 5.")


if __name__ == "__main__":
    main()
