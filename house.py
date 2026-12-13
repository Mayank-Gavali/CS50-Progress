# name= input("What's your name?: ")
# if name == "Harry" or "Hermione" or "Ron":
#     print("Welcome to Gryffindor!")
# else:
#     print("Who?")    

# def select_house(name):
#   # Clean up spaces and handle empty inputs safely
#   clean_name = name.strip()
#   if not clean_name:
#     return "Please enter a valid name."

#   first_letter = clean_name[0].upper()

#   # Check specific names first, then sort by the first letter
#   if clean_name.lower() == "harry":
#     return "Welcome to Gryffindor!"
#   elif first_letter in ["G", "A", "B", "C", "D", "E", "F"]:
#     return f"Your name starts with {first_letter}. Welcome to Gryffindor!"
#   elif first_letter in ["S", "H", "I", "J", "K", "L", "M"]:
#     return f"Your name starts with {first_letter}. Welcome to Slytherin!"
#   elif first_letter in ["R", "N", "O", "P", "Q", "T"]:
#     return f"Your name starts with {first_letter}. Welcome to Ravenclaw!"
#   elif first_letter in ["U", "V", "W", "X", "Y", "Z"]:
#     return f"Your name starts with {first_letter}. Welcome to Hufflepuff!"
#   else:
#     return "Please enter a name starting with a standard letter."



# We can use Matchcase to end this. 

name = input("What's your name?: ")
match name:
    case "Harry" | "Hermione" | "Ron":
        print("Welcome to Gryffindor!")
    case "Draco":
        print("Welcome to Slytherin!")
    case "Luna":
        print("Welcome to Ravenclaw!")
    case "Cedric":
        print("Welcome to Hufflepuff!")
    case "Mayank":
        print("Welcome to Gryffindor!") 
    case _:
        print("Who are you?")