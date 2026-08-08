import sqlite3
from pathlib import Path

diretorio_projeto = Path(__file__).resolve().parent.parent
banco = diretorio_projeto / "py" / "payload.txt"
arquivo_db = diretorio_projeto / "banco.db"

conexao = sqlite3.connect(arquivo_db)
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS banco (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cpf TEXT NOT NULL
    )
""")

with open(banco,"r", encoding="utf-8") as arquivo:
    valores = arquivo.read()

valores = valores.strip("[]\n")
nome, cpf = valores.split(",")
nome = nome.strip()
cpf = cpf.strip()

cursor.execute("""
    INSERT INTO banco (nome, cpf) VALUES (?, ?)

""", (nome, cpf))

conexao.commit()
conexao.close()
