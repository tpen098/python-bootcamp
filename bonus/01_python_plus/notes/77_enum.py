from enum import Enum


class Status(Enum):
    NEW = "New"
    ONGOING = "Ongoing"
    DONE = "Done"


status = Status.DONE
print(status == Status.DONE)
print(status.value)
print(Status("Dnoe"))
