def check_perfect(num):
    if num < 1:
        return False
    divisors_sum = sum(i for i in range(1, num) if num % i == 0)
    return divisors_sum == num

def main():
    num = int(input("Enter a number: "))
    if check_perfect(num):
        print(f"{num} is a perfect number.")
    else:
        print(f"{num} is not a perfect number.")

if __name__ == "__main__":
    main()