# file_handling_demo.py

import csv

# ---------- TEXT FILE OPERATIONS ----------

try:
    # 1. Create text file & 2. Write user data into file
    with open("user_data.txt", "w") as file:
        name = input("Enter your name: ")
        age = input("Enter your age: ")
        file.write(f"Name: {name}\n")
        file.write(f"Age: {age}\n")

    print("\nData written to user_data.txt")

    # 3. Read file contents
    with open("user_data.txt", "r") as file:
        print("\nReading file contents:")
        print(file.read())

    # 4. Append data to file
    with open("user_data.txt", "a") as file:
        city = input("Enter your city: ")
        file.write(f"City: {city}\n")

    print("\nData appended successfully.")

    # Read again after appending
    with open("user_data.txt", "r") as file:
        print("\nUpdated file contents:")
        print(file.read())

except FileNotFoundError:
    print("Error: File not found.")
except IOError:
    print("Error: File operation failed.")

# ---------- CSV FILE OPERATIONS ----------

try:
    # 6. Create CSV file using csv module
    with open("students.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)

        # Write header
        writer.writerow(["ID", "Name", "Course"])

        # 7. Write multiple rows
        writer.writerow([1, "Alice", "Python"])
        writer.writerow([2, "Bob", "Java"])
        writer.writerow([3, "Charlie", "C++"])

    print("\nCSV file created and data written.")

    # 8. Read CSV data
    with open("students.csv", "r") as csvfile:
        reader = csv.reader(csvfile)
        print("\nReading CSV data:")
        for row in reader:
            print(row)

except Exception as e:
    print("CSV Error:", e)

# 9. Files are closed properly using 'with' statement
