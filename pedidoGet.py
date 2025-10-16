import requests

dados = requests.get("https://viacep.com.br/ws/06514105/json/")

print(dados.json()['logradouro'])
print(dados.json().get('logradouro'))
