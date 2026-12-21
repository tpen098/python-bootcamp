from converter import km_to_miles, liters_per_100_km

distance = 250
fuel = 20

print(f"{distance} km is {km_to_miles(distance):.1f} miles")
print(f"Fuel use: {liters_per_100_km(fuel, distance):.1f} L per 100 km")
