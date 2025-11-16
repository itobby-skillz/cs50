camel_case = input("camelCase: ")
snake_case = ""
for c in camel_case:
    snake_case += c if c.islower() else f"_{c.lower()}"
print("snake_case", snake_case)
