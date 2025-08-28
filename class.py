# Parent class: Device
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class: Smartphone (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        # Call parent constructor
        super().__init__(brand, model)
        self.os = os
        self.storage = storage

    def phone_details(self):
        return f"📱 {self.device_info()} runs on {self.os} with {self.storage}GB storage."

    def make_call(self, contact):
        return f"Calling {contact}... "


# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "iOS", 256)
phone2 = Smartphone("Samsung", "Galaxy S24", "Android", 512)

print(phone1.phone_details())
print(phone1.make_call("Jackline"))
print(phone2.phone_details())
