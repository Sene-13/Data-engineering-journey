"""Validate the Quality and Correctness of Passwords.
Must not be empty.
Must contain at least eight characters.
Must include at least 1 uppercase and 1 lowercase.
Must not be the same as email.
Must not contain any spaces.
Must start and end with a letter or digit"""

email = input("Your email: ")
password = input("Your password: ")
if password == "":
    print("This field is required")
elif password != password.strip():
    print("Remove extra spaces")
elif len(password) < 8:
    print("Password must be at least 8 characters")
elif password == password.upper() or password == password.lower():
    print("Password must include at least 1 uppercase and 1 lowercase")
elif password == email:
    print("Password must not be the same as email")
elif not (password[0].isalnum() and password[-1].isalnum()):
    print("Password must start and end with a letter or digit")
else:
    print("Password is valid")