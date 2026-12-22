def cal_cube(no):
    return no * no * no

def main():
    value = int(input("Enter a number : "))
    result = cal_cube(value)
    print(f"Square of {value} is : {result}")


if __name__ == "__main__":
    main()
