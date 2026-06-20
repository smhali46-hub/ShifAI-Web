import csv
import os

file_name = "progress.csv"

print("\n--- ShifAI Progress Report ---")

if not os.path.exists(file_name):
    print("No progress found yet.")
else:
    with open(file_name, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) == 3:
                print(f"Date: {row[0]} | Exercise: {row[1]} | Reps: {row[2]}")