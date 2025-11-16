import sys
import csv
from tabulate import tabulate

args_count = len(sys.argv)
if args_count != 2:
    sys.exit(f"Too {'many' if args_count > 2 else 'few'} command line arguments!")

fileName = sys.argv[1]

if not fileName.endswith(".csv"):
    sys.exit("Not a csv file!")

try:
    table = []
    with open(fileName) as file:
        reader = csv.reader(file)
        for pizza_type, small, large in reader:
            table.append([pizza_type, small, large])

    print(tabulate(table, headers="firstrow", tablefmt="grid"))
except FileNotFoundError:
    sys.exit("File does not exist!")
