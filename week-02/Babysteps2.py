"""Validate the Quality and Correctness of email Values:
Must not be empty.
Must contain '.' and '@'.
Must contain exactly one '@' symbol.
Must end with .com, .org, or .net.
Must not be longer than 254 characters.
Must start and end with a letter or digit."""

email = input("What's your email? ")
if email == "":
    print("This field is required")
elif '.' not in email or '@' not in email or email.count('@') != 1:
    print("invalid email")
elif not email.endswith((".com" or ".org" or ".net")):
    print("missing domain name")
elif len(email)>254:
    print("email is too long")
elif not (email[0].isalnum() and email[-1].isalnum()):
    print("email must start and end with a letter or digit")
else:
    print("valid email")