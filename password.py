saved_pass = "Lol, I have a password"
password_enter = input("Enter your password: ")
password_confirm = input("Please confirm your password: ")
if password_enter != password_confirm:
    print("Please enter the same password in both fields.")
else:
    print("Password accepted!")    

match saved_pass == password_confirm:
    case True:
        print("Password confirmed!")
    case False:
        print("Passwords do not match. Please try again.")