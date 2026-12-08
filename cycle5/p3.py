import datetime as d

print("Today is",d.date.today())
print("Tomorrow is",d.date.today()+ d.timedelta(days=1))
print("Yesterday is",d.date.today()- d.timedelta(days=1))
