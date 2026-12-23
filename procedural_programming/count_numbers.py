def count_digits(no):
    count = 0
    while no>0:
        no = int(no/10)
        count = count + 1
    return count

def main():
    value = int(input("Enter a Number :"))
    result = count_digits(value)
    print(f"Number of digits in number {value} is {result}")

if __name__ == "__main__":
    main()
