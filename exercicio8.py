n1 = 0
for i in range(5):
    n = int(input("Digite um número: "))
    if n < 0:
        print(f"Número negativo informado :(")
    if n % 2 == 0:
        n1 += 1
print(f"{n1} são pares")