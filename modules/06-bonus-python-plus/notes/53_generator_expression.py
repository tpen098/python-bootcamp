from sys import getsizeof

as_list = [number ** 2 for number in range(100_000)]
as_generator = (number ** 2 for number in range(100_000))

print(getsizeof(as_list))
print(getsizeof(as_generator))
print(sum(as_generator))
