# students = ["Hermione", "Ron", "Harry"]
# print(students[0])
# This will print "Hermione"
# for students in students:
#     print(students)
# This will print all the names in the list of students one by one.


# And now what if i have to express the 'students' in numbers like 'for i in students: print(#and heres should be the number)'

# so we'll do the following!!!

# Here, we'll use a new function called len which counts how many strings are there in the list/
# for i in range(len(students)):
#     print(students[i])

# This all stuff was not looking good at all. We will simplify it and make it more readable. 

students = {
    "Hermione":"Gryffindor",
    "Harry":"Gryffindor",
    "Ron":"Gryffindor",
    "Draco":"Slytherin"

}

for student in students:
    print(student, students[student], sep="> ")
