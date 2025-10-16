import requests 
dados=requests.get("https://68dea911898434f4135597e4.mockapi.io/Restaurante")
# print(dados.json()['prato'])
# print(dados.json().get('prato'))
print(dados.json())

result = dados.json()

# for para percorer cad item 
# print(result)
for item in result:
    prato=item.get('Prato')

    if prato == 'lasanha':
        print('achei o gordinho')
    else:
        print('ta fit')