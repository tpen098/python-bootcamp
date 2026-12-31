staff = [("HR", "Ana"), ("Tech", "Ben"), ("HR", "Carla")]
teams = {}

for department, name in staff:
    if department not in teams:
        teams[department] = []
    teams[department].append(name)

print(teams)
