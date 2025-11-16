new_input = input("Input: ")
output = ""
to_omit = "aeiou"

for letter in new_input:
    if letter.lower() not in to_omit:
        output += letter
        # Alternative solution
    # if letter.lower() in to_omit:
    #     output = output.replace(letter, '')
print(f"Output: {output}")
