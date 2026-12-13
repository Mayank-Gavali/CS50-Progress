# Asking User For His/Her name
name = input("What is your name? ")

# Say Hello to the new user and welcome them to the program
# name = name.strip()
# This automatically capitalizes the first letter of the name and lowercases the rest of the letters in the string
# name = name.capitalize()
# Let's say if you typed your full name and only your first name is capitalized, the rest of the letters will be lowercased. For example, if you typed "jOhN dOe", it will be converted to "John doe". For that we use the following string method.
# name = name.title()

# And also instead of writng all the string methods in seperate lines, we can chain them up in one single line as follows:
name = name.strip().title()
print(f"Hello, {name} Welcome to the program!")


# And let's say if you are too lazy and don't wanan write the string methodfs seperately so you can just write them after the input function as follows:
user_wife_name = input("What is your wife's name? ").strip().title()
print(f"Hello, {user_wife_name}!, Nice to have you at the program!")


