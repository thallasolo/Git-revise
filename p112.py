# Insert codeere
def calc_sale_price(amount,member):
	if member:
		# Members receive a 15% discount (0.15)
		amount = amount - (amount * 0.15)
		return amount
	else:
		# Non-members get a 5% discount (0.05)
		amount = amount - (amount * 0.05)
		return amount
 
	# Round amount to two decimal places
	# Save back in the amount variable
	# Insert code here

	# Return amount to the main program
	# Insert code here

# Example price (already provided)
full_price = 150.50
 
# Call function for members
member_price = calc_sale_price(full_price, True)
print("Member price:",member_price)

# Call function for non-members
non_member_price = calc_sale_price(full_price, False)
print("Non-member price:",non_member_price)