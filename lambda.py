# lambda é uma forma de contrução de função mais simplificada
#exemplos:

#dobrar = lambda x: x*2
#print(dobrar(5)) --> 10

#lambda x: x * 2
#       │     │
#       │     └── expressão retornada
#       └──────── parâmetro



# map() --> atribui lambda a todos os elementos em  uma lista
#numeros = [1,2,3,4,5,6]
#resultado = map(lambda x:x*2, numeros)
#print(list(resultado)) --> [2,4,6,8,10,12]




#filter()
#numeros = [1,2,3,4,5,6]
#pares = filter(lambda x: x % 2 == 0, numeros)
#print(list(pares)) --> [2, 4, 6]



#sorted()
#alunos = [("Ana", 20), ("Bruno", 18), ("Carla", 25)]

# Ordenar pela idade (segundo item da tupla)
#ordenado = sorted(alunos, key=lambda x: x[1])
#print(ordenado)  # [('Bruno', 18), ('Ana', 20), ('Carla', 25)]
