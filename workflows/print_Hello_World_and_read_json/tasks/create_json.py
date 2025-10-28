import json 

print("json criado com sucesso!")

data = {
    "nome": "João", 
    "idade": 30, 
    "cidade": "São Paulo"   
}

# Abre ou cria o arquivo data.json para escrita
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)