students = {}

while True:
    choice = input("\n1:Add student 2:Add grade 3:Report 4:All 5:xit\nChoose: ")

    if choice == "1":
        name = input("student name: ")
        students[name] = []

    elif choice == "2":
        name = input("student name: ")
        grade = float(input("grade: "))
        students[name].append(grade)

    elif choice == "3":
        name = input("student name: ")
        grades = students[name]  
        avg = sum(grades) / len(grades) 
        print(f"Grades: {grades},Avg: {avg:.2f}")

    elif choice == "4":
        for n, g in students.items():
            avg = sum(g) / len(g) if g else 0
            print(f"{n}: {avg:.2f}")

    elif choice == "5": 
        break       