horas = int(input("Quantas horas você assiste por semana de streaming: "))*4
#valor * 4 porque são 4 semanas no mês
pagamento = float(input("Quanto R$ você gasta paga por mês: "))

print(f"Você gasta por hora: R${(pagamento/horas):.2f}")