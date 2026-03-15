home={
    "name":"abhay patel",
    "rollnumber":444,
    "gender":"male",
    "food":"pizza",
    "price":200,
    "quantity":"very nice",
    "age": 21,
    "rollnumber":444,
    "gender":"male",
}
print(type(home))
print(home)
print(home["age"])
print(home["price"])
print(home["gender"])
print(home["food"])
print(home["quantity"])
home["city"]="surat"
print(home)
home["phone numbers"]= 1234567890
print(home)
home.pop("phone numbers")
print(home)
print(home.keys())
print(home.values())
print(home.items())



