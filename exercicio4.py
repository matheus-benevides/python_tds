dolar = 5.31
euro = 6.16

reais = float(input("Quantos R$ você quer converter: "))
print(f"Você quer converter R$ {reais} \nAtualmente o Dolar está valendo R${dolar} e o Euro está valendo R${euro}\nVocê tem: {reais/dolar:.2f} USD e {reais/euro:.2f} EUR")