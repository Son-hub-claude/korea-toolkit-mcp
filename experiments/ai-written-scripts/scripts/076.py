# packages: pymongo mongomock
# task: CRUD and aggregation on MongoDB
from datetime import datetime, timezone

import mongomock
from pymongo import ASCENDING, DESCENDING
from pymongo.errors import DuplicateKeyError

client = mongomock.MongoClient()
db = client["shop"]
orders = db.orders
users = db.users

users.create_index([("email", ASCENDING)], unique=True)
users.insert_one({"email": "a@x.com", "name": "Ann"})
try:
    users.insert_one({"email": "a@x.com", "name": "Dup"})
except DuplicateKeyError:
    print("duplicate email rejected")

result = orders.insert_many([
    {"user": "Ann", "total": 30, "status": "paid", "at": datetime.now(timezone.utc)},
    {"user": "Ann", "total": 70, "status": "paid", "tags": ["gift"]},
    {"user": "Bob", "total": 20, "status": "new"},
])
print("inserted", len(result.inserted_ids))

for doc in orders.find({"total": {"$gte": 25}}, {"_id": 0, "user": 1, "total": 1}).sort("total", DESCENDING):
    print(doc)

orders.update_one({"user": "Bob"}, {"$set": {"status": "paid"}, "$inc": {"total": 5}})
orders.update_many({}, {"$push": {"tags": "2024"}})

pipeline = [
    {"$match": {"status": "paid"}},
    {"$group": {"_id": "$user", "spent": {"$sum": "$total"}, "n": {"$sum": 1}}},
    {"$sort": {"spent": -1}},
]
print(list(orders.aggregate(pipeline)))
orders.delete_one({"user": "Bob"})
print(orders.count_documents({}), orders.distinct("user"))
print(orders.find_one({"tags": "gift"})["total"])
