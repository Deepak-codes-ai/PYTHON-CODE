rent = int(input("Enter your flat rent : "))
food = int(input("Enter your food expenses :"))
electricity_spend = int(input("Enter your electricity expenses :"))
chrge_per_unit = int(input("Enter your electricity charge per unit :"))
person = int(input("Enter number of persons :"))

total_bill = electricity_spend * chrge_per_unit

output = (food + rent + total_bill) / person
print("Each person has to pay:", output)
