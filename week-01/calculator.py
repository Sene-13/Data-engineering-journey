"""Command-line NYSC Allowance Budget Calculator"""
Allowance = 77000
feeding = int(input("Food: "))
transportation = int(input("T-fare: "))
data = int(input("Data: "))
savings = int(input("Savings: "))
Total_budget = feeding + transportation + data + savings
Balance = Allowance - Total_budget
print(f"Total Budget; ₦{Total_budget:,}")
print(f"Remaining Balance; ₦{Balance:,}")

