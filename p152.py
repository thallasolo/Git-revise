temperatures = {"monday": 32, "tuesday": 28, "wednesday": 35, "thursday": 30, "friday": 29}

hottest_day = None
coolest_day = None
high_temp = 0
low_temp = None

temp_30 = {}

for temp in temperatures:
    if temperatures[temp] > high_temp:
        high_temp = temperatures[temp]
        hottest_day = temp

    if low_temp is None or temperatures[temp] < low_temp:
        low_temp = temperatures[temp]
        coolest_day = temp

    if temperatures[temp] >= 30:
        temp_30[temp] = temperatures[temp]
print(f"Highest temperature : {high_temp}, and {hottest_day}")
print(f"Lowest temperature {low_temp}  and {coolest_day}")
print(f"temperature more or eqaul to 30 : {temp_30}")