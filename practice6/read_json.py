import json
with open("data.json","r") as f:
    data = json.load(f)
#打印整个字典
print(data)
#访问具体字段
print("Name:", data["name"])