from dataclasses import dataclass


@dataclass
class Employee:
    name: str
    leave_days: int = 15


@dataclass
class Manager(Employee):
    team_size: int = 0


carla = Manager("Carla Diaz", 20, 4)

print(carla)
print(isinstance(carla, Employee))
