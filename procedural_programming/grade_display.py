def main():
    percentage = float(input("Enter the percentage: "))
    if percentage >= 75:
        print("Distinction")
    elif percentage >= 60:
        print("First Class")
    elif percentage >= 50:
        print("Second Class")
    else:
        print("Fail")

if __name__ == "__main__":
    main()