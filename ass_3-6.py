from sys import getsizeof

def details(value):
    print("Type of value is : ",type(value))
    print("Memory Address of value is : ",id(value))
    print("size of value in bytes is :",getsizeof(value))


def main():
    number = input("Enter a value :")
    print("Number is =>",number)
    details(number)

if __name__ == "__main__":
    main()