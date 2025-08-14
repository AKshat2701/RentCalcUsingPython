# input we need from the user 
# total rent 
# total food ordered for snacking
#electicity units spend
#charge per unit 
#total no of persons living 

#output 
#total amount 

rent = int(input("Enter your hostel flat rend = "))

food = int(input("Enter the amount of food ordered = "))

electricity_spend = int(input("Enter the amount of electricity spend = "))

charge_per_unit = int(input("Enter the charge per unit = "))

persons = int(input("Enter the no of persons living in room or flat = "))

total_bill = electricity_spend * charge_per_unit
output = (food + rent + total_bill) / persons

print("Each person will pay = ", output)