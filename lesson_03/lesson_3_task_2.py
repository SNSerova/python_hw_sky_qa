# 2. Список объектов

from smartphone import Smartphone

catalog = []

catalog.append(Smartphone("Samsung", "Galaxy S23", "+79001234567"))
catalog.append(Smartphone("Apple", "iPhone 15", "+79002345678"))
catalog.append(Smartphone("Xiaomi", "Redmi Note 12", "+79003456789"))
catalog.append(Smartphone("Huawei", "P50", "+79004567890"))
catalog.append(Smartphone("Google", "Pixel 8", "+79005678901"))

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
