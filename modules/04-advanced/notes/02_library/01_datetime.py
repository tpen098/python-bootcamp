from datetime import datetime, timedelta

now = datetime.now()
print(now)
print(now.strftime("%Y-%m-%d %H:%M:%S"))

due = now + timedelta(days=14)
print("Due:", due.strftime("%B %d, %Y"))
