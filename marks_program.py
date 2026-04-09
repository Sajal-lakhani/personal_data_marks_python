# Personal Data
name = "Saju Solanki"
age = 23
course = "Software Engineering"
institute = "Sub campus umerkot"

# Print personal data
print(f"My Name: {name}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"Institute: {institute}")

# Marks list
marks = [85, 72, 90, 65, 78]

for mark in marks:
    if mark >= 80:
        print(f"Mark: {mark} - Excellent")
    elif mark >= 70:
        print(f"Mark: {mark} - Good")
    elif mark >= 60:
        print(f"Mark: {mark} - Average")
    else:
        print(f"Mark: {mark} - Needs Improvement")