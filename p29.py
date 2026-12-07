total_minutes = 137
each_session = 25

total_sessions =  total_minutes // each_session
left_over = total_minutes % each_session
left_time = (total_minutes + each_session - 1 )// each_session
print("the total session:",total_sessions)
print("The left over time:",left_over)
print("The partial one:",left_time)