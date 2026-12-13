# x = float(input("Enter the value of x: "))
# print(round(z , 2))
# There is another way to round the quotient of x and y to the desired number of decimal places by using the 'f' string formatting method as follows:
# print(f"{z:.2f}")

# z = round(x +y)
# print(f"{z:,}")
# print(z)
# There is also one more way to round the sum of x and y to the nearest integer by using the 'round' function as follows:

# print(f"The sum of {x} and {y} is {round(x+y)}")
def main():
    x = float(input("What's x?: "))
    print(f"The square of x is: {square(x)}")

def square(n):
    return n * n  
main()

    


