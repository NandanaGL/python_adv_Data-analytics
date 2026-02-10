import csv
path=input("Enter the path of the csv file: ")
with open(path, 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)