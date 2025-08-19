from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["first"]
collection = db["teacher"]


# data = {"name": "vivek", "age": 23, "city": "Auckland"}
# collection.insert_one(data)

# for doc in collection.find():
#     print(doc)


# collection.delete_one({"name": "Alice"})


# collection.update_one({"name": "Alice"}, {"$set": {"age": 26}})