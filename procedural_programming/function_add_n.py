def addition_up_to_n(no):
    sum = 0
    for i in range(1,no+1):
        sum = sum + i
    return sum
    

def main():
    value = int(input("Enter Number :"))
    result = addition_up_to_n(value)
    print(f"Addition up to number {value} is : {result}")

if __name__ == "__main__":
    main()