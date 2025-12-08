import os

nome = input("Digite seu nome: ")
tentativas = 3

saldo = 0.00
logado = False
while True:
    if logado == False:
        senha = input("Digite sua Senha: ")
        if senha == "123456":
            print(f"Olá {nome}. Seja bem-vindo ao nosso banco!")
            while True:
                logado = True
                atividade = int(input(f"Seu saldo é de R${saldo:.2f}\nVocê deseja:\n[1] - Sacar   [2] - Depositar   [3] - PIX   [4] - Sair : "))
                if atividade == 1:
                    print(f'Seu saldo é R${saldo:.2f}\n')
                    qntd = float(input("Quantos R$ você quer sacar? R$"))
                    if qntd > saldo:
                        os.system("cls")
                        print("Erro! Saldo Insuficiente")
                    else:
                        saldo -= qntd
                        os.system("cls")
                elif atividade == 2:
                    print(f"Seu saldo é R${saldo:.2f}\n")
                    qntd = float(input("Quantos R$ você quer depositar? R$"))
                    saldo += qntd
                    os.system("cls")
                elif atividade == 3:
                    chave = input("Digite a Chave Pix para qual você deseja enviar dinheiro: ")
                    qntd = float(input("Quantos R$ você quer enviar? R$"))
                    if qntd > saldo:
                        os.system("cls")
                        print("Erro! Saldo Insuficiente")
                    else:
                        os.system("cls")
                        print(f"Sucesso! Você enviou R${qntd:.2f} para a Chave Pix: {chave}")
                        saldo -= qntd
                elif atividade == 4:
                    os.system("cls")
                    print(f"\nSr.(a){nome} seu saldo final é R${saldo:.2f}")
                    print(f"Adeus Sr.(a){nome} até a próxima.")
                    break
                else:
                    print("Opção Inválida!")
        else:
            tentativas -= 1
            if tentativas == 0:
                print("Sua senha foi bloqueada! Por favor, dirija-se a um de nossos caixas.")
                break
            else:
                print(f"Senha incorreta! Você ainda tem {tentativas} tentativas restantes.")
    else:
        break