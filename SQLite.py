import sqlite3

conexao = sqlite3.connect("evolu-o/pedidos.sqlite")
cursor = conexao.cursor()

# 1. Anexa o arquivo de clientes
cursor.execute("ATTACH DATABASE 'evolu-o/clientes.sqlite' AS banco_clientes;")

# 2. Compara o cliente_id (de clientes) com o id (de pedidos)
cursor.execute("""
SELECT * 
FROM banco_clientes.clientes 
JOIN pedidos ON banco_clientes.clientes.cliente_id = pedidos.id
""")

relacao = cursor.fetchall()

for linha in relacao:
    print(linha)

conexao.close()