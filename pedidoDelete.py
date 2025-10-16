import requests 

dados=requests.get("https://68dea911898434f4135597e4.mockapi.io/Restaurante")
retorno=dados.json()

print('seu  pedido esta certo?')
id = input('digite o id que voce quer deletar')

requests.delete(f"https://68dea911898434f4135597e4.mockapi.io/Restaurante/{id}")