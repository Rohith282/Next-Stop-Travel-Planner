from database.mongodb import users_collection

users_collection.delete_many({})
print("All users deleted")
