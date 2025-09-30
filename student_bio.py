students = [
    {"name": "Daniel Moyo",  "age": 20, "major": "Computer Science"},
    {"name": "Bob",    "age": 21, "major": "Mechanical Engineering"},
    {"name": "Carlos", "age": 22, "major": "Mathematics"},
    {"name": "Diana",  "age": 19, "major": "Biology"},
    {"name": "Eve",    "age": 23, "major": "Economics"},
]

def format_bio(student: dict) -> str:
    """Return a formatted bio string for a student dict."""
    name = student.get("name", "Unknown")
    age = student.get("age", "Unknown")
    major = student.get("major", "Undeclared")
    return f"Student Name: {name}\nAge: {age}\nMajor: {major}\n"

def main():
    for student in students:
        print(format_bio(student))

if __name__ == "__main__":
    main()
