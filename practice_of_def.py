# def sum(add):
#     print(f"The answer of addition of {x} and {y} is: {add}")

# x = float(input("Enter the value of x: "))
# y = float(input("Enter the value of y: "))
# sum_var = (x + y)
# sum(sum_var)
# def greet_learner(name = "Learner"):
#     print(f"Greetings, {name}!, Welcome to this learning platform!")
# greet_learner() # Calling the function without passing any argument, so it will use the default value of the parameter 'name' which is "Learner"
# g_l = input("Kindly enter your name: ")
# greet_learner(g_l)
# def main():
#     name = input("What is your name?: ")
#     hello(name)

# def hello(to):
#     print(f"Hello, {to}!")
# main()
# def hello(to="Coder"):
#     print(f"Hello, {to}!")


# hello() # Calling the function without passing any argument, so it will use the default value of the parameter 'to' which is "Coder"
# name = input("What is your name?: ")
# hello(name)
def main():
    name = input("What is your name?: ")
    hello(name)
    greetings = input("How are you doing today?: ")
    greet()



def hello(to="Coder"):
    print("hello, " , to + "!")

def greet(greet="I hope you are doing well!"):
    print(greet)  


main()    
 