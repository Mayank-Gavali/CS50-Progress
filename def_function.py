# def is a function in Python which allows the user to define their own functions. 
# def hello(to_name = "User"): #def ining a function called hello with a parameter 'to_name' which has a default value of "User"
#     print(f"Hello, {to_name}!")

# hello() # Calling the function without passing any argument, so it will use the default value of the parameter 'to_name' which is "User"
# name_user = input("What is your name?: ")
# hello(name_user)

   
def main():
    # This is the main function where the program starts exe
    date_entry = input("Enter today's date in the format YYYY-MM-DD: ")
    print(f"Thank you for sharing today's date with us and letting us know that today is: {date_entry}")
    weather_today = input("What is the weather like today?: ")
    print(f"Thank you for sharing the weather information and letting us know that today it's: {weather_today}")
    

def date(default_date = "2012-03-07"): #defining a function called date with a parameter 'default_date' which has a default value of "2012-03-07"
    return default_date

def weather(default_weather = "Sunny"): #defining a function called weather with a parameter 'default_weather' which has a default value of "Sunny"
    return default_weather

main() # Calling the main function to start the program
