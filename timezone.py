from datetime import datetime
import pytz

uk_time = datetime.now(pytz.timezone("Europe/London"))
print(f"Current time in UK is {uk_time.strftime('%I:%M:%S %p')}")

us_time = datetime.now(pytz.timezone("America/New_York"))
print(f"Current time in US is {us_time.strftime('%I:%M:%S %p')}")