import requests

# Adicione seu token aqui (ele será injetado automaticamente pelo GitHub Actions)
DISCOGS_TOKEN = 'seu_token_aqui'

# Função para coletar os itens da Wantlist
def get_wantlist_items():
    url = 'https://api.discogs.com/users/andreldants/wants'
    headers = {
        'Authorization': f'Discogs {DISCOGS_TOKEN}'
    }
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Erro ao acessar a API: {response.status_code}, {response.text}")

# Executar a função
if __name__ == "__main__":
    try:
        items = get_wantlist_items()
        print(items)  # Aqui você irá processar e armazenar os dados
    except Exception as e:
        print(e)
