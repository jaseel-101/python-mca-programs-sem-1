import datetime
import time
import calendar
now=datetime.datetime.now()
print("current date and time is",datetime.datetime.now())
print("year is",datetime.datetime.now().year)
print("Month is",datetime.datetime.now().month)
print("weeknumber of the year:",now.strftime("%W"))
print("weekday of the week:",now.strftime("%w"))
print("day of year:",now.strftime("%j"))
print("day of month:",now.strftime("%d"))
print("Day of week",now.strftime("%A"))

