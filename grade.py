# def main():
#     score_grade = float(input("Enter score: "))

# def score(score_grade):
#     if score_grade >= 90 and score_grade <= 100:
#         print("Grade: A")
#     elif score_grade >= 80 and score_grade <90:
#         print("Grade: B")
#     elif score_grade >= 70 and score_grade <80:
#         print("Grade: C")
#     elif score_grade >= 60 and score_grade <70:
#         print("Grade: D")
#     else:
#         print("Grade: F") 

# main()
# score = float(input("Enter score: "))
# print(f"Your score is: {score}")
# if score >= 90 and score <= 100:
#     print("Grade: A" and "Excellent, You Aced the test!")
# elif score >= 80 and score <90:
#     print("Grade: B" and "Good job, You did well on the test!")
# elif score >= 70 and score <80:
#     print("Grade: C" and "Keep up the good work!")
# elif score >= 60 and score <70:
#     print("Grade: D" and "You passed, but there's room for improvement.")
# else:
#     print("Grade: F" and "You failed, but don't give up! Keep trying and you'll improve.")

# Well I think that we should increase the readability of the code by shrinking it down to a more concise version. Here's a more compact version of the code:
# score = float(input("Enter score: "))              
# if 90 <= score <= 100:
#     print("Grade: A - Excellent, You Aced the test!")
# elif 80 <= score < 90:
#     print("Grade: B - Good job, You did well on the test!") 
# elif 70 <= score < 80:
#     print("Grade: C - Keep up the good work!")
# elif 60 <= score < 70:
#     print("Grade: D - You passed, but there's room for improvement.")
# else:
#     print("Grade: F - You failed, but don't give up! Keep trying and you'll improve.")
# This version of code is more concise and easier to read.

# And we can make the code more concise further. Here's an even more concise version of the code that maintains readability:
# score = float(input("Enter score: "))
# if score >= 90:
#     print("Grade: A - Excellent, You Aced the test!")
# elif score >= 80:
#     print("Grade: B - Good job, You did well on the test!")
# elif score >= 70:
#     print("Grade: C - Keep up the good work!")
# elif score >= 60:
#     print("Grade: D - You passed, but there's room for improvement.")
# else:
#     print("Grade: F - You failed, but don't give up! Keep trying and you'll improve.")

def main():
    score_grade = float(input("Enter your exam score: "))
    score(score_grade)

def score(score_grade):
    if score_grade >= 90:
        print("Grade: A - Excellent, You Aced the test!")
    elif score_grade >= 80:
        print("Grade: B - Good job, You did well on the test!")
    elif score_grade >= 70:
        print("Grade: C - Keep up the good work!")
    elif score_grade >= 60:
        print("Grade: D - You passed, but there's room for improvement.")
    else:
        print("Grade: F - You failed, but don't give up! Keep trying and you'll improve.")


main()


