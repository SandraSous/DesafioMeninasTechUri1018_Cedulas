cedulas = [100, 50, 20, 10, 5, 2, 1]
valor = int(input())
valor_inicial = valor
print(f"{valor_inicial}")
for cedula in cedulas:
    quantidade = valor // cedula
    valor %= cedula
    print(f"{quantidade} nota(s) de R$ {cedula},00")
    
