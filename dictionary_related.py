# Remove unused or empty values from a dictionary
data = {
    "name": "Alice",
    "age": 25,
    "email": "",
    "phone": None,
    "address": "123 Street",
    "hobbies": []
}

cleaned = {}
for key,value in data.items():
    if value:
        cleaned[key] = value
        
print(cleaned)


# Store multiple data items for the same ID
data_dict = {}

def add_data(id, value):
    if id not in data_dict:
        data_dict[id] = []  # Initialize list if ID is new
    data_dict[id].append(value)
    
add_data(1, "Alice")
add_data(1, "Bob")
add_data(2, "Charlie")
add_data(2, "David")
add_data(3, "Eve")

print(data_dict)