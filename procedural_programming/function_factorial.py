def cal_factorial(no):
    fact = 1
    for i in range(1, no+1):
        fact = fact * i
    return fact

def main():
    value = int(input("Enter a Number :"))
    result = cal_factorial(value)
    print(f"Factorial of {value} : {result}")

if __name__ == "__main__":
    main()