import csv
import os 

file_name = input("Enter CSv file name: ")

if not  os.path.exists(file_name) or not file_name.endswith(".csv"):
    print("Error: File not found or invalid format (must be .csv).")
else:
     valid_rows =[]

     with open(file_name, "r")as file:
          reader = csv.reader(file)
          header = next(reader)

          for row in reader:
            if len(row) < 6 or "" in row:
              print("Skipped (missing data):", row)
            elif not row[5].isdigit() or int(row[5]) <= 0:
              print("Skipped (invalid duration):", row)
            else:
             valid_rows.append(row)

print("Success! Valid row loaded:", len(valid_rows))             
