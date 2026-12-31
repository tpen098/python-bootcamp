# TODO: Turn this class into a dataclass, with city defaulting to "Manila"
class Contact:
    def __init__(self, name, phone, city):
        self.name = name
        self.phone = phone
        self.city = city


contact = Contact("Ana Cruz", "0917 000 0000", "Cebu")
print(contact)
