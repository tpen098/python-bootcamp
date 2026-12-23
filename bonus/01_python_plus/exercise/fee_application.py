def apply_fee(amount, fee, label):
    new_total = amount + fee(amount)
    print(f"{label}: {new_total:.2f}")
    return new_total


# TODO: Import partial
# TODO: Build each function from apply_fee
add_vat = None  # TODO: Add 12%
add_service_fee = None  # TODO: Add 100
apply_discount = None  # TODO: Take off 10%

add_vat(1_000)
add_service_fee(1_000)
apply_discount(1_000)
