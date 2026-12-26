#attendance tracker


total_students = int(input("Enter number of students: "))

p = 0
a = 0

for i in range(1, total_students + 1):
    status = input(f"Enter attendance for student {i} (present/absent): ").lower()

    if status == "p":
        p += 1
    elif status == "a":
        a += 1
    else:
        print("Invalid input")
        
print("\n----- Attendance Report -----")
print("Total Students:", total_students)
print("Present Students:", p)
print("Absent Students:", a)
