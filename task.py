print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
tip_percent = tip / 100
total_tip =  tip_percent * bill
total_bill = total_tip + bill
bill_split = total_bill / people
amount = round(bill_split, 2)
print(f"each person should pay is : $ {amount}")



