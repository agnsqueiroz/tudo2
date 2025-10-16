import requests

url = 'https://68dea911898434f4135597e4.mockapi.io/Restaurante'

res = requests.get(url)
pedidos = res.json()


for pedido in pedidos:
    if  '4' in pedido.get('Mesa'):
        requests.delete(f"{url}/{pedido['id']}")
        print(f"Pedido {pedido['id']} apagado")

