import json


def convert_format_one(data):
    return {
        "customer_id": data["customer_id"],
        "name": data["name"],
        "email": data["email"],
        "purchase_amount": data["purchase"]
    }


def convert_format_two(data):
    return {
        "customer_id": data["id"],
        "name": data["customer_name"],
        "email": data["contact"],
        "purchase_amount": data["amount"]
    }


# Reading first data source
with open("data_format_1.json", "r") as file:
    data1 = json.load(file)


# Reading second data source
with open("data_format_2.json", "r") as file:
    data2 = json.load(file)


# Convert into common format
customer1 = convert_format_one(data1)
customer2 = convert_format_two(data2)


# Combine data
final_data = [
    customer1,
    customer2
]


# Save output
with open("output.json", "w") as file:
    json.dump(final_data, file, indent=4)


print("Data conversion completed successfully!")