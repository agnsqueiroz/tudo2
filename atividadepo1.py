import requests
url=('https://68dea911898434f4135597e4.mockapi.io/restaurante')

response=requests.get(url)
pedido=response.json()

for pedidos in pedido:
    nome_pedido=pedidos.get('Prato')
    id=pedidos.get('id')
    

    if nome_pedido in 'pizza':
        requests.delete(url/id)


    else:
        print(f'pedido {id} nao e pizza. mantido')