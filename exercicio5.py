preco_camisa = 12.5
qntd_camisa = int(input("Quantas camisas de R$12.5 você quer comprar: "))
valor = 12.5*qntd_camisa

if qntd_camisa > 0:
    if qntd_camisa <= 5:
        valor_final = valor-(valor*0.03)
        print(f"Você tem desconto de 3% na sua compra de R${valor}, o valor final da compra será: {valor_final:.2f}")
    if qntd_camisa > 5 and qntd_camisa <= 10:
        valor_final = valor-(valor*0.05)
        print(f"Você tem desconto de 5% na sua compra de R${valor}, o valor final da compra será: {valor_final:.2f}")
    if qntd_camisa > 10:
        valor_final = valor-(valor*0.07)
        print(f"Você tem desconto de 7% na sua compra de R${valor}, o valor final da compra será: {valor_final:.2f}")
else:
    print("Quantidade inválida")
