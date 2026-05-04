from datetime import datetime
from selenium import webdriver
from database import init_db, save
import time

from pages.Selenium.holidu_results_sl import ResultsPageSelenium
from utils import limpar_preco
from pages.Selenium.holidu_home_sl import HomeSelenium

def executar_cenario(home, cenario, checkin, checkout):
    if cenario == "apenas_cidade":
        home.search_click()

    elif cenario == "com_datas":
        home.select_date(checkin, checkout)
        home.search_click()
    
    elif cenario == "com_hospedes":
        home.select_person(2)
    
    elif cenario == "completo":
        home.select_date(checkin, checkout)
        home.select_person(2)

def run(cenario="completo", checkin="04/03/", checkout="06/03/"):
    print(f"\n Cenário: {cenario}")

    start_time = time.time()
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')

    driver = webdriver.Chrome(options=options)
    home = HomeSelenium(driver)

    try:
        driver.get("https://www.holidu.pt/")
        home.accept_cookies()
        home.search_destination("Algarve")

        executar_cenario(home, cenario, checkin, checkout)

        results = ResultsPageSelenium(driver)
        results.wait_for_results()

        cards = results.get_cards()
        tempo_total = time.time() - start_time
        print(f"Número de imóveis encontrados: {len(cards)} | Tempo gasto: {tempo_total:.2f} segundos")

        for card in cards:
            try:
                data = results.extract_card_data(card)

                dados = {
                    "id": f"selenium_{data['id_imovel']}",
                    "titulo": data["titulo"],
                    "preco": limpar_preco(data["preco"]),
                    "link": data["link"],
                    "checkin": checkin if cenario in ["com_datas", "completo"] else "N/A",
                    "checkout": checkout if cenario in ["com_datas", "completo"] else "N/A",
                    "agora": datetime.now(),
                    "tool": f"Selenium ({cenario})"
                }

                save(dados)
                print(f"{dados['titulo'][:25]}... - €{dados['preco']}")

            except Exception as e:
                print(f"Erro ao extrair card: {e}")
                continue

    finally:
        driver.quit()

if __name__ == "__main__":
    init_db()
    for cenario in ["apenas_cidade", "com_datas", "com_hospedes", "completo"]:
        run(cenario)