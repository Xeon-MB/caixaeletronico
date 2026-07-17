def deposito(saldoat, valoradd):
    return saldoat + valoradd

def saque(saldoat, valortirado):
    return saldoat - valortirado



saldoat = 1000
op = 0

while op != 4:
    print("--------------Banco--------------") 
    print("1 - Ver saldo")
    print("2 - depositar")
    print("3 - sacar")
    print("4 - sair")
    op = int(input(""))
    
    if op == 1:
        print(f"O saldo atual é {saldoat}")
    elif op == 2:
        valoradd = int(input("Qual será o valor adicionado? "))
        saldoat = deposito(saldoat, valoradd)
        print("Valor adicionado!")
    elif op == 3:
        valortirado = int(input("Qual será o valor tirado? "))
        if valortirado <= saldoat:
            saldoat = saque(saldoat, valortirado)
        else:
            print("Quer roubar meu banco krl?")
    elif op == 4:
        print("Programa encerrado")
    else:
        print("Escreve uma opção no menu randola")


