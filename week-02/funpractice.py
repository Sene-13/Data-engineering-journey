"""Build a program that checks if a transaction amount is valid, suspicious, or over-limit."""

deposit = int(input("Your Deposit: "))
if deposit < 5: 
    print("Amount should be at least 5 dollars") 
elif deposit > 100000 and deposit <= 300000:
    print("Amount is above limit")
elif deposit > 300000:
    print("Account has been suspended. Visit our nearest bank branch")
else:
    print("Amount is valid")