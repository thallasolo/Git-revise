Bus_capacity = 45
total_people = 90

full_buses = total_people / Bus_capacity
print(f"Full buses {full_buses}")
last_bus = total_people - full_buses * Bus_capacity
print(last_bus)
empty_seats = Bus_capacity - last_bus
print(empty_seats)
total_buses = full_buses + 1
print(total_buses)