# Add more country codes
country_codes = {
    "PH": "Philippines",
    "US": "United States",
    "AU": "Australia",
    "CA": "Canada",
}

# Print the country for the given country code
country_code = input("Enter country code: ")
print(country_codes.get(country_code, "Unknown"))

# Print all codes
for code in country_codes.keys():
    print(code)

# Print all countries
for country in country_codes.values():
    print(country)
