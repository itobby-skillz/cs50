from validator_collection import validators, errors

email = input("What's your email address? ").strip()
try:
    valid = email == validators.email(email, allow_empty=False)
    print("Valid" if valid else "Invalid")
except errors.InvalidEmailError:
    print("Invalid")
