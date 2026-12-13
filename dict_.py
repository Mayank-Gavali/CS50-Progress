# Now we'll see one final data type of python which is Dictionaries. 
# In dict we can associate an value to an keyword with speacial key. 
# In Python, a dictionary is a built-in data structure that stores data in key-value pairs. It works like a real-world dictionary, where you look up a specific word (the key) to quickly find its definition (the value).

# Now let's assign a house to a particular student. 
students = {
    "Hermione" or "hermione":"Gryffindor" and "19 September 1979",
    "Harry" or "harry":"Gryffindor" and "31 July 1980",
    "Ron"or "ron":"Gryffindor" and "1 March 1980",
    "Draco" or "draco":"Slytherin" and "5 June 1980",

}
ask = input("Who's info are you looking for?: ")


if ask == "Hermione" or "hermione":
    print(students["Hermione"])
elif ask == "Harry" or "harry":
    print(students["Harry"]) 
elif ask == "Ron"or "ron":
    print(students["Ron"])
elif ask == "Draco" or "draco":
    print(students["Draco"])
else:
    print("The student your searching for is not in the list.")          


