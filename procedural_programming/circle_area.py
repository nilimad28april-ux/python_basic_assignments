
import math
def circle_area(radius):    
    return math.pi * (radius ** 2)

def main():
    radius = float(input("Enter the radius of the circle: "))
    result = circle_area(radius)
    print(f"The area of the circle is: {result}")

if __name__ == "__main__":
    main()