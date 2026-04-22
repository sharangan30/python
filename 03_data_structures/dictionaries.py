# Dictinaries store data as key-value pairs

student = {
    "name": "Sharangan",
    "age": 18,
    "program": "Honours Math"
}

# Adding new keys and values
student["year"] = 1
# Printing entire dictionary
print(student)
print(student.get("grade"))
print(student.get("name", "Not found"))

# Takes a string and returns a dictionary where each key is a word and each value is how many times that word appears
def word_count(n):
    word_dict = {}
    n = str(n)
    for word in n.split():
        word_dict[word] = word_dict.get(word, 0) + 1
    return word_dict

print(word_count("the cat sat on the mat the"))