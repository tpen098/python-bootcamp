from collections import defaultdict

staff = [("HR", "Ana"), ("Tech", "Ben"), ("HR", "Carla")]
teams = defaultdict(list)

for department, name in staff:
    teams[department].append(name)

print(dict(teams))
