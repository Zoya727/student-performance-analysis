subjects = ["Maths", "Science", "English"]

names = []
marks = []

# Input
count = 1
while count <= 10:
    name = input("\nEnter name of student: ")
    names.append(name)

    student_marks = []
    for subject in subjects:
        m = input("   " + subject + " marks (0-100): ")
        while not m.isdigit() or int(m) > 100:
            print("   Invalid! Enter a number from 0 to 100.")
            m = input("   " + subject + " marks (0-100): ")
        student_marks.append(int(m))

    marks.append(student_marks)
    count = count + 1

# Report
averages = []
results = []

print("\n\nNo  Name      Maths  Science  English  Total  Average")
print("-" * 50)

for i in range(len(names)):
    total = sum(marks[i])
    average = total / 3

    if min(marks[i]) >= 35:
        result = "PASS"
    else:
        result = "FAIL"

    if result == "FAIL":
        grade = "Needs Improvement"
    elif average > 75:
        grade = "Distinction"
    elif average >= 60:
        grade = "First Class"
    else:
        grade = "Second Class"

    averages.append(average)
    results.append(result)

    print(f"{i+1:<4}{names[i]:<11}{marks[i][0]:<7}{marks[i][1]:<9}{marks[i][2]:<9}{total:<7}{average:.2f}")

    print("   Result:", result)
    print("   Grade :", grade)
    print()

# Highest and lowest average
highest = max(averages)
lowest = min(averages)

print("\nHighest average:", round(highest, 2))
for i in range(len(names)):
    if averages[i] == highest:
        print("   Topper  :", names[i])

print("Lowest average :", round(lowest, 2))
for i in range(len(names)):
    if averages[i] == lowest:
        print("   Lowest  :", names[i])

# Pass and fail count
passed = 0
failed = 0
for r in results:
    if r == "PASS":
        passed = passed + 1
    else:
        failed = failed + 1
print("\nStudents passed:", passed)
print("Students failed:", failed)

# Students above 75%
print("\nStudents scoring above 75%:")
found = False
for i in range(len(names)):
    if averages[i] > 75:
        print("  ", names[i], "-", round(averages[i], 2))
        found = True
if found == False:
    print("   None")
