import re
#
# email = input("What's your email? ").strip()
#
# v = (re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE))
# print("Valid" if v else "Invalid")
#

# Walrus Operator
name = input("What's your name? ").strip()
if matches := re.search(r"^(.+),\s*(.+)$", name):
    name = matches.group(2) + " " + matches.group(1)
print(f"Hello, {name}")
