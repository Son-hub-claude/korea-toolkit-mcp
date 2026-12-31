# packages: faker
# task: generate fake test data
import csv
import json
from collections import OrderedDict

from faker import Faker
from faker.providers import BaseProvider

Faker.seed(1234)
fake = Faker(["en_US"])


class ProductProvider(BaseProvider):
    def product(self):
        return self.random_element(["Widget", "Gadget", "Doohickey"])


fake.add_provider(ProductProvider)

users = []
for _ in range(20):
    users.append({
        "id": fake.unique.random_int(1000, 9999),
        "name": fake.name(),
        "email": fake.unique.email(),
        "address": fake.address().replace("\n", ", "),
        "joined": fake.date_between(start_date="-2y", end_date="today").isoformat(),
        "product": fake.product(),
        "plan": fake.random_element(OrderedDict([("free", 0.7), ("pro", 0.3)])),
    })

with open("users.csv", "w", newline="") as fh:
    writer = csv.DictWriter(fh, fieldnames=users[0].keys())
    writer.writeheader()
    writer.writerows(users)

with open("users.json", "w") as fh:
    json.dump(users, fh, indent=2)

multi = Faker(["fr_FR", "ja_JP", "de_DE"])
print([multi.name() for _ in range(5)])
print(fake.profile(fields=["username", "birthdate"]))
print(fake.company(), fake.ipv4_private(), fake.uuid4())
print(fake.sentence(nb_words=8))
for u in users[:3]:
    print(u)
