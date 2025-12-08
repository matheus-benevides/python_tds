"""
# TODOS OS EXEMPLOS

print("Hello World!")

from datetime import datetime

ano_atual = datetime.now().year
ano_fundacao = 1930
mundiais = 3
clube = "SPFC"

print(f"O {clube} possui {mundiais} titulos mundiais.")
print(f"O {clube} possui {ano_atual - ano_fundacao} anos de existência.")

escola = "Senai"
curso = "Técnico em Desenvolvimento de Sistemas"
uc = "Lógica de Programação e Algoritmos"

print(f"Escola: {escola}\nCurso: {curso}\nUnidade Curricular: {uc}")

print(f"Matrícula do Junior é {25:06d}.")
print(f"Matrícula do Alice é {14785:06d}.")
print(f"Matrícula do Jóse é {10:06d}.")

pi = 3.14159265352384626433
print(f"Pi: {pi}.")
print(f"Pi: {pi:.2f}.")
"""
"""
print(f'Programa de empréstimo. Responda: (0-Não ou 1-Sim)')
nome_negativado = int(input("Possui nome negativado? "))
if nome_negativado == 1:
    print("Não pode realizar empréstimo")
else:
    carteira_assinada = int(input("Possui carteira assinada? "))
    if carteira_assinada == 0:
        print("Não pode realizar empréstimo")
    else:
        possui_casa_propria = int(input("Possui casa própria? "))
        if possui_casa_propria == 0:
            print("Não pode realizar empréstimo")
        else:
            print("Conceder empréstimo")
"""

a1 = list(range(10,14))
a2 = list(range(10,14,2))
a3 = list(range(16,10,-1))
a4 = list(range(16,10,-2))

print(f"INCREMENTO:\n{a1}\n{a2}\nDECREMENTO:\n{a3}\n{a4}\nFIM\n")


for i in range(20):
    print(i)
print("END\n")

while True:
    n1 = float(input("Digite o 1° Número: "))
    n2 = float(input("Digite o 2° Número: "))
    if n2 == 0:
        print(f"Divisor não pode ser 0.")
        break
    print(f"{n1} / {n2} = {(n1/n2):.2f}")
print("END\n")