import json
from pathlib import Path

nome = input("Digite seu nome: ")
idade = int(input("Digite quantos anos voce tem: "))
cidade = input("Digite em qual cidade voce vive: ")

novo_cliente = {
    "nome": nome,
    "idade": idade,
    "cidade": cidade
}

#"c:/Users/estef/OneDrive/Área de Trabalho/evolução/evolu-o/SQLite.py"
#com o parent.parent o arrquivo que esta assim ""c:/Users/estef/OneDrive/Área de Trabalho/evolução/evolu-o/SQLite.py"" passa a ser>>>
# C:\Users\estef\OneDrive\Área de Trabalho\evolução e depois com o / "clientes.json" >>>
#C:\Users\estef\OneDrive\Área de Trabalho\evolução\evolu-o\clientes.json


arquivo_clientes = Path(__file__).parent.parent / "clientes.json"


if arquivo_clientes.exists():
    with open(arquivo_clientes, "r", encoding="utf-8") as arquivo:
        try:
            cliente = json.load(arquivo)
        except json.JSONDecodeError:
            cliente = []
else:
    cliente = []

cliente.append(novo_cliente)
with open(arquivo_clientes, "w",  encoding="utf-8") as arquivo:
    json.dump(cliente, arquivo, ensure_ascii=False, indent=4)

print("Cliente cadastrado com sucesso!")