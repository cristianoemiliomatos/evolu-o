import json
from pathlib import Path

payload_texto = Path(__file__).parent.parent / "py" / "payload.txt"
arquivo_json = Path(__file__).parent.parent/ "clientes.json"

with open(payload_texto,"r", encoding="utf-8") as arquivo:
    leitura = arquivo.read()

pacote_json = json.loads(leitura)

with open(arquivo_json, "r", encoding="utf-8") as arquivo:
    arquivos_json = json.load(arquivo)

arquivos_json.append(pacote_json)

with open(arquivo_json, "w", encoding="utf-8") as arquivo:
    json.dump(arquivos_json, arquivo, indent=4, ensure_ascii = False)