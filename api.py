import requests

url = "https://viacep.com.br/ws/13473720/json/"

dados = requests.get(url)

endereco = dados.json()

#print(endereco)

# "alunoum :"platini"
# "alunodois : rafael"

# ""
print(f"meu endereço é {endereco["logradouro"]} bairro {endereco["bairro"]} localidade {endereco["localidade"]}" ) 

