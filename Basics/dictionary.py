# a collection of key:value pairs 
# ordered and changeable . No duplicate



capitals = {"USA": "Washington D.C",
            "India":"New York",
            "China":"Beijing",
            "Russia":"MOscow"}

#print(dir(capitals))
#print(help(captials))

print(capitals.get("India"))
#
print(capitals.get("Russia"))


if capitals.get("Russia"):
    print(f"Capital  exits:")
else:
    print(f"That capital does not exits.")



capitals.update({"Germany":"Berlin"})

capitals.update({"USA":"Detroit"})

capitals.pop("China")
#remove latest
capitals.popitem()
print(capitals)

keys = capitals.keys()
print(keys)

for key in capitals:
    print(key)

#values 

values = capitals.values()
print(values)

for value in values:
    print(value)

items = capitals.items()
print(items)


for key, value in capitals.items():
    print(f"{key}:{value}")