import random
from datetime import datetime
from pathlib import Path

attendees_file = Path(__file__).parent / "data" / "attendees.txt"
names = attendees_file.read_text().splitlines()

winner = random.choice(names)
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
print(f"{timestamp} Winner: {winner}")
