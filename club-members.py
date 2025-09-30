

# Store 5 students as tuples (name, age)
students = [
    ("Alice", 20),
    ("Bob", 21),
    ("Charlie", 19),
    ("David", 22),
    ("Eve", 20)
]

# Create two sets representing different clubs
club_A = {students[0], students[1], students[2]}   # Alice, Bob, Charlie
club_B = {students[2], students[3], students[4]}   # Charlie, David, Eve

# List all members of each club
print("=== Club A Members ===")
for member in club_A:
    print(member)

print("\n=== Club B Members ===")
for member in club_B:
    print(member)

# Find common members
common = club_A & club_B
print("\n🤝 Common Members (in both clubs):")
for member in common:
    print(member)

# Find members unique to each club
unique_A = club_A - club_B
unique_B = club_B - club_A

print("\n🎯 Unique Members in Club A:")
for member in unique_A:
    print(member)

print("\n🎯 Unique Members in Club B:")
for member in unique_B:
    print(member)
