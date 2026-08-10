import sqlite3
from pathlib import Path

banco = Path(__file__).parent.parent / "banco.db"

conexao = sqlite3.connect(banco)
cursor = conexao.cursor()

cursor.execute("""
SELECT cliente.id,cliente.nome, SUM(vendas.valor) AS total_gasto
FROM vendas INNER JOIN cliente ON vendas.cliente_id = cliente.id
GROUP BY cliente.nome, cliente.id
ORDER BY total_gasto ASC

""")
resultado = cursor.fetchall()
for cliente_id, nome, total_gasto in resultado:
    print(f" {cliente_id} - {nome} - {total_gasto}")

conexao.commit()
conexao.close()
