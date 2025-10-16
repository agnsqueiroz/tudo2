import requests

pedido={
'Prato':'lasanha',
'Sobremesa':'sorvete',
 'Bebida':'suco de laranja',
'Mesa': '4'
}
requests.post('https://68dea911898434f4135597e4.mockapi.io/Restaurante',pedido)


