import csv

data = [
    ["Name", "Department", "Score"],
    ["Adity", "Computer Science", 89],
    ["Riya", "Electrical", 76],
    ["Amit", "Mechanical", 65],
    ["Priya", "Civil", 92],
    ["Rahul", "Electronics", 81]
]

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("✅ data.csv created successfully!")

