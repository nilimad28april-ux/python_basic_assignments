def number_factors(num):
    factors_list = []
    for i in range(1,num+1):
        if num % i == 0:
            factors_list.append(i)
    return factors_list

def main():
    value = int(input("Enter a Number :"))
    result = number_factors(value)
    print("Factors of number are :",result)


if __name__ == "__main__":
    main()