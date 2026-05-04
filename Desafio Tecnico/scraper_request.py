import requests
import time
from datetime import datetime
from database import init_db, save

def run_requests(cenario="completo", checkin="2026-03-04", checkout="2026-03-06"):
    ''' Scrapping direto com requests '''
    print(f"\n Cenário: {cenario}")
    
    url = "https://api.holidu.com/old/rest/v6/search/offers"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/144.0.0.0",
        "Accept": "application/json"
    }

    params = {
        "searchTerm": "Algarve, Portugal",
        "pageIndex": "1",
        "pageSize": "20",
        "domainId": "1158",
        "locale": "pt-PT",
        "currency": "EUR"
    }

    if cenario in ["com_datas", "completo"]:
        params["checkin"] = checkin
        params["checkout"] = checkout
        
    if cenario in ["com_hospedes", "completo"]:
        params["adults"] = "2"

    try:
        start_time = time.time()
        
        resposta = requests.get(url, headers=headers, params=params)
        
        if resposta.status_code == 200:
            banco_de_dados = resposta.json()

            lista_imoveis = banco_de_dados.get("offers", [])
            
            tempo_total = time.time() - start_time
            print(f"Número de imóveis encontrados: {len(lista_imoveis)} | Tempo gasto: {tempo_total:.2f} segundos")

            for imovel in lista_imoveis:
                try:
                    id_imovel = imovel.get("id", "")
                    
                    titulo = imovel.get("details", {}).get("name", "Sem Título")
                    preco = imovel.get("price", {}).get("total", 0.0)
                    
                    dados = {
                        "id": f"api_{cenario}_{id_imovel}",
                        "titulo": titulo,
                        "preco": float(preco),
                        "link": f"https://www.holidu.pt/d/{id_imovel}",
                        "checkin": checkin if cenario in ["com_datas", "completo"] else "N/A",
                        "checkout": checkout if cenario in ["com_datas", "completo"] else "N/A",
                        "agora": datetime.now(),
                        "tool": f"Requests API ({cenario})"
                    }

                    save(dados)
                    print(f"{dados['titulo'][:30]}... - €{dados['preco']}")
                
                except Exception as e:
                    print(f"Erro ao extrair dados do JSON: {e}")
                    continue
        else:
            print(f"O Servidor bloqueou a entrada: {resposta.status_code}")

    except Exception as e:
        print(f"Falha de conexão: {e}")

if __name__ == "__main__":
    init_db()
    for cenario in ["apenas_cidade", "com_datas", "com_hospedes", "completo"]:
        run_requests(cenario)