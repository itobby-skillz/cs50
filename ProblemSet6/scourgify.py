import sys
import csv

args_count = len(sys.argv)
if args_count != 3:
    error = f"Too {'many' if args_count > 3 else 'few'} command line arguments!"
    sys.exit(error)

inputFile = sys.argv[1]
outputFile = sys.argv[2]
if not (inputFile.endswith(".csv") or outputFile.endswith(".csv")):
    sys.exit("Not a csv file!")

try:
    table = []
    with open(inputFile) as file, open(outputFile, "w") as outFile:
        reader = csv.DictReader(file)
        writer = csv.writer(outFile)
        writer.writerow(["first", "last", "house"])
        for row in reader:
            last, first = row["name"].strip().split(", ")
            writer.writerow([first, last, row["house"]])
except FileNotFoundError:
    sys.exit("File not found")
