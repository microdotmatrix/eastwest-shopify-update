import csv

# Debug script to check CSV structure
input_file = 'EastWest_9-29-25.csv'

with open(input_file, 'r', newline='') as infile:
    reader = csv.reader(infile)
    header = next(reader)
    print("Header:", header)
    print("Column names:", [col.strip() for col in header])
    
    # Check first few rows
    for i, row in enumerate(reader):
        if i < 3:
            print(f"Row {i+1}:", row)
        if i >= 3:
            break
