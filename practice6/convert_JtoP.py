import json
json_string = '{"name":"Bob","age":18,"city":"DC"}'
data = json.loads(json_string)
print(data["name"])