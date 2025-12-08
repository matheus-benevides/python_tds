nome = input("Digite seu nome: ")
tentativas = 3

for i in range(3):
    senha = input("Digite sua Senha: ")
    if senha == "123456":
        print(f"Olá {nome}. Seja bem-vindo ao nosso banco!")
        break
    else:
        tentativas -= 1
        if tentativas == 0:
            print("Sua senha foi bloqueada! Por favor, dirija-se a um de nossos caixas.")
        else:
            print(f"Senha incorreta! Você ainda tem {tentativas} tentativas restantes.")

## O extra está no arquivo exercicio9_1.py