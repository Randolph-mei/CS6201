import json
data = {"name": "David","age": 18,"city":"Chicago"}
with open("output.json","w") as f:
    json.dump(data,f)