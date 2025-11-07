{
  "name": "Carol",
  "age": 22,
  "city": "Boston"
}
import json

with open("data.json", "r") as f:
    data = json.load(f)   # 文件 → dict
print(data)