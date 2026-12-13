def main():
    x = int(input("What's x?: "))
    if is_even():
        print("Even")
    else:
        print("Odd")    

# def is_even(n):
#     if n % 2 == 0:
#         return True
#     else:
#         return False
# main()
 
# Instead of writing `if` and `else` in four lines, I can compose them in just one line. Just watch how I do it in the following code snippet:  
def is_even(n):
    return True if n % 2 == 0 else False
# That's how you do it!!!      