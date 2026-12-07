start = int(input("Enter seconds:"))
hours = start // 3600
minutes = start % 3600 // 60
seconds = start  % 60 
print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")
