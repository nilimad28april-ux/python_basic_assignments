def cal_square(no):
    return no * no

def main():
    value = int(input("Enter a number : "))
    result = cal_square(value)
    print(f"Square of {value} is : {result}")


if __name__ == "__main__":
    main()
