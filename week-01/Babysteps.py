""" Receive Input from User and use conditional statements to ensure right input and restrict certain age demographic""" 

name = input("What's your name? ")
age = int(input("How old are you? "))
if age < 18:
 print("You must be 18 or older to create an account")
elif name == "":
 print ("Please, this field is required")
else:
 print("You are good to go")

 """Check if a user's name is not empty and the age is greater than or equal to 18"""

name = "Precious"
age = 12
print(name.strip() != "" and age >= 18)

"""Check if the password is at least 8 characters long and does not contain spaces"""

password = "merlin20     " 
print(len(password) >= 8 and password == password.strip())

"""Check if a User's email is not empty, contains @, and ends with .com"""

email = "nabilah@gmail.org"
print(email != "" and "@" in email and email.endswith (".com" ))

"""Check if a username is a string, is not None, and is longer than five characters"""

name = 1234
print(isinstance(name,str) and len(name) > 5)

"""Check if the user is either an Admin or a Moderator and either they are not banned or have verified their email"""

role = "Moderator"
is_banned = False
is_verified = False
print(role is("Admin" or "Moderator" ) and (not is_banned or is_verified))