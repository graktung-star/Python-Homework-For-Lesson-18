import calendar

print("The months of the year are:\n")
for month in calendar.month_name:
    if month:  # skips the empty string at index 0
        print(month)