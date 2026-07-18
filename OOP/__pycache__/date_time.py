import datetime
date = datetime.date(2025, 1, 2)
print(date)

today = datetime.date.today()
print(today)

time = datetime.time(12, 30, 0)
print(time)

current_time = datetime.datetime.now()
current_time = current_time.strftime("%H:%M:%S %m-%d-%y")
print(current_time)


target_datetime = datetime.datetime(2020, 1, 2, 12, 30, 1)
current_date_time = datetime.datetime.now()

if target_datetime < current_date_time:
    print(f"Target date '{target_datetime}' has passed.")
else: 
    print(f"Target date '{target_datetime}' has to come. ")