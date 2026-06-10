import calendar

year = int(input("Enter year: "))

months = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12
}

start = input("Enter start month: ")
end = input("Enter end month: ")

if start.isdigit():
    start = int(start)
else:
    start = months[start.lower()]

if end.isdigit():
    end = int(end)
else:
    end = months[end.lower()]

for month in range(start, end + 1):
    print(calendar.month(year, month))