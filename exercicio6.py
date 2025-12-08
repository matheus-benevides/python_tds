import requests #Biblioteca para fazer requisições HTTP

cep = input("Digite seu CEP (somente números): ")
cep = cep.replace('-',"") #Quando o usuário digitar - vai virar nada (ou seja tirar)

if len(cep) != 8 or not cep.isdigit(): #Se for diferente de 8 e não tiver nada digitado
    print("CEP inválido! Digite até 8 números.")
else:
    url = f"https://viacep.com.br/ws/{cep}/json"
    resposta = requests.get(url)
    dados = resposta.json()

if "erro" in dados:
    print("CEP não encontrado.")
else:
    logradouro = dados.get("logradouro", "")
    complemento = dados.get("complemento", "")
    bairro = dados.get("bairro", "")
    cidade = dados.get("localidade", "")
    estado = dados.get("uf", "")
    print(f"\n --- Endereço encontrado\n Logradouro: {logradouro}\n Complemento: {complemento}\n Bairro: {bairro}\n Cidade: {cidade}\n Estado: {estado}")