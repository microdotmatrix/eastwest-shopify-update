import csv
import os

# Input and output file paths
input_file = 'EastWest.csv'
output_file = 'EastWest_updated.csv'

# Read the CSV file and process it
with open(input_file, 'r', newline='', encoding='utf-8-sig') as infile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames
    
    # Prepare rows for output
    rows = []
    for row in reader:
        # Add EW_DM- prefix to ProdCode
        row['ProdCode'] = f"EW_DM-{row['ProdCode']}"
        rows.append(row)

# Write the updated CSV file
with open(output_file, 'w', newline='') as outfile:
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Processing complete!")
print(f"Input file: {input_file}")
print(f"Output file: {output_file}")
print(f"Total rows processed: {len(rows)}")
