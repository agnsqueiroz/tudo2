import requests 

def consultar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()
        if "erro" not in dados:
            print("\📍 Informações encontradas")
            print(f"CEP:  {dados.get('cep')}")
            print(f"Rua: {dados.get('logradouro')}")
            print(f"Bairros: {dados.get('bairro')}")
            print(f"Cidades: {dados.get('cidade')}")
        else:
            print("Cep não encontrado.")
    else:
        print("Erro ao conectar á API do ViaCep")





cep = input("Digite o CEP (apenas números): ")
consultar_cep(cep)