def student_details(**kwargs):
    print("Student Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

student_details(
    name="Krishna",
    Python=90,
    Maths=85,
    English=88
)
