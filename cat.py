# This is mainly a practice program for learning loops. 
# First, we'll practice a while loop. 
# i = 0
# while i < 5:
#     print("Meow")
#     i += 1

# Now it's time to get to know about 'For' Loop. 
# But before learning the for loop, we need to get learning about lists. 
# List is a data type in Python in which you can store multiple data types in square brackets, separated by commas. 
# for i in [0, 1, 2]:
#     print("Meow")
# This was very basic function code of a for loop, but you kind of think that if I want to print "meow" a million times, do I have to print 0, 1, 2, to 999,999 to get one million meows? Think that practical? Are we going to sit down and write that much? No, so we are going to use one simplified function called `range`, which can help us in this.     
# for i in range(3):
#     print("Meow")


# Now let's get something different. Let's ask the user to enter the number of times they want to meow the cat. 

# Here, we'll use a while loop instead of for, and also we'll use the `True` keyword with that. 

# while True:
#     n = int(input("Enter the number of times you want to meow the car: "))
#     if n > 0:
#         break
#     else:
#         print("Please enter a positive number.")

# for _ in range(n):
#     print("Meow")

# let's create a function for Meow. That would be great.


def main():
    name = get_number()
    meow(name)

def get_number():
    while True:
        n = int(input("Enter the number of times you want to meow the cat: "))
        if n > 0:
         return n
         break
        else:
            print("Please enter a positive number.")
        continue      

def meow(n):
   for _ in range(n):
      print("Meow")             

main()

    