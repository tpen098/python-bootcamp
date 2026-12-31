from time import perf_counter, sleep

start = perf_counter()
sleep(1.5)
end = perf_counter()

print(f"Elapsed: {end - start:.2f} seconds")
