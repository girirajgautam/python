# student={
#     "name": "Alice",
#     "age": 21,
#     "courses": ["Math", "Science", "Art"],
#     "grade": "A"
# }
# # print(student["grade"])  # Output: A


# # print(student.pop("age"))
# # print(student) # Output: ['Math', 'Science', 'Art']
# # student={
# #     "name": "Alice",
# #     "age": 21,
# #     "courses": ["Math", "Science", "Art"],
# #     "grade": "A"
# # }
# # print(student.pop("courses"))
# # print(student)  
# for x in student:
#     print(x)
# student={
#     "name": "Alice",
#     "age": 21,
#     "courses": ["Math", "Science", "Art"],
#     "grade": "A"
# },

# "name": "Bob",
# "age": 22,
# "courses": ["History", "Math"],
# "grade": "B"


# print(student)
dictionary1 = {
    "name": "Alice",
    "age": 21,
    "courses": ["Math", "Science", "Art"],
    "grade": "A"
}
dictionary2 = {
    "name": "Bob",
    "age": 22,
    "courses": ["History", "Math"],
    "grade": "B"
}
dictionary2=dictionary1.copy()
print(dictionary2)