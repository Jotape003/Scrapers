import requests
import json
import time

def run_spies_graphql(origem="CPH", quantidade=20):
    ''' Extração de API GraphQL do Spies.dk (Afbudsrejser) '''
    print(f"\n✈️  SPIES.DK INICIADO | Origem: {origem}")

    # A URL da API GraphQL
    url = "https://origo.nltg.com/"

    # Os Headers (Note a presença do 'marketunit')
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/145.0.0.0",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "marketunit": "sd",          # sd = Spies Denmark
        "x-caller-app": "lastminutesales"
    }

    # A Query GraphQL. Nós inserimos as variáveis 'origem' e 'quantidade' dinamicamente usando f-strings.
    # Esta query diz exatamente quais "gavetas" nós queremos que o servidor devolva.
    graphql_query = f"""
    {{
      lmsTrips(first: {quantidade}, orderBy: DATE, departureCode: ["{origem}"]) {{
        edges {{
          node {{
            date {{
              raw
            }}
            duration
            destinationCode
            numFreeSeats
            departure {{
              name
            }}
            offers {{
              price
              type
            }}
            hotel {{
              content {{
                geographical {{
                  country {{
                    name
                  }}
                }}
              }}
            }}
          }}
        }}
      }}
    }}
    """

    # O payload que será enviado no corpo do POST
    payload = {
        "query": graphql_query
    }

    try:
        
        # ATENÇÃO: No GraphQL usamos POST e passamos o payload no parâmetro 'json'
        resposta = requests.post(url, headers=headers, json=payload)
        
        if resposta.status_code == 200:
            # O servidor nos devolve um JSON estruturado exatamente como pedimos na Query
            banco_de_dados = resposta.json()
            
            # Navegando nas gavetas do GraphQL
            # O caminho padrão geralmente é data -> nome_da_query -> edges
            viagens = banco_de_dados.get("data", {}).get("lmsTrips", {}).get("edges", [])
            
            print(f"Número de viagens encontradas: {len(viagens)}\n")

            for viagem in viagens:
                try:
                    # A viagem inteira fica dentro de uma gaveta chamada 'node'
                    node = viagem.get("node", {})
                    
                    data_saida = node.get("date", {}).get("raw", "Sem data")
                    duracao = node.get("duration", "N/A")
                    assentos_livres = node.get("numFreeSeats", "N/A")
                    
                    # Para pegar o destino e o hotel, temos que descer algumas gavetas
                    destino = node.get("hotel", {}).get("content", {}).get("geographical", {}).get("country", {}).get("name", "Destino Desconhecido")
                    
                    # Uma viagem pode ter várias ofertas (ex: Quarto duplo, Quarto simples). Pegamos a primeira se existir.
                    ofertas = node.get("offers", [])
                    preco = ofertas[0].get("price", 0.0) if ofertas else 0.0
                    
                    print(f"✅ {destino} | {duracao} noites | Saída: {data_saida[:10]} | Assentos: {assentos_livres} | DKK {preco}")

                except Exception as e:
                    print(f"⚠️ Erro ao extrair viagem: {e}")
                    
        else:
            print(f"❌ O Servidor bloqueou ou a query está errada. Código: {resposta.status_code}")
            print(resposta.text)

    except Exception as e:
        print(f"❌ Falha de conexão: {e}")

if __name__ == "__main__":
    # Vamos buscar 10 viagens saindo de Copenhague (CPH)
    run_spies_graphql(origem="CPH", quantidade=10)