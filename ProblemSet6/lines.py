import sys

args_count = len(sys.argv)
if args_count != 2:
    sys.exit(f"Too {'many' if args_count > 2 else 'few'} command line arguments!")

fileName = sys.argv[1]

if not fileName.endswith(".py"):
    sys.exit("Not a Python file!")
try:
    lines = []
    with open(fileName) as file:
        for line in file.readlines():
            if line.strip() and (not line.strip().startswith("#")):
                lines.append(line.strip())

    print(f"Line Count: {len(lines)}")
except FileNotFoundError:
    sys.exit("File does not exist!")
