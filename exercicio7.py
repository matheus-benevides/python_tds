while True:
    n = int(input("Quantos números você quer fazer a média: "))
    n2 = 0
    if(n < 0):
        print(f"Número negativo")
        break
    else:
        for i in range(n):
            n1 = int(input("Digite o número:"))
            n2 += n1
            n2/n
        print(f"Média {n2/n}")
        break