import csv

with open('students.csv') as file:
    data = list(csv.DictReader(file))

print("Total Students Records:", len(data))

total = 0
for row in data:
    total = total + int(row['MARKS'])

average = total / len(data)
print("Average MARKS:", average)

print("\n--- Result ---")
for row in data:
    if int(row['MARKS']) >= 50:
        result = "Pass"
    else:
        result = "Fail"
    print(row['NAME'], row['SUBJECT'], row['MARKS'], result)

print("\n--- Need Help Students ---")
for row in data:
    if int(row['MARKS']) < 50:
        print(row['NAME'], "needs help in", row['SUBJECT'])
