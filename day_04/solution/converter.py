KM_PER_MILE = 1.609


def km_to_miles(km):
    return km / KM_PER_MILE


def liters_per_100_km(liters, km):
    return liters / km * 100


def main():
    print(km_to_miles(100))


if __name__ == "__main__":
    main()
