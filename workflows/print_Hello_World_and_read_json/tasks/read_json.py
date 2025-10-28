import json

print("lendo json...")

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"nome: {data['nome']}, idade: {data['idade']}, cidade: {data['cidade']}", data)

