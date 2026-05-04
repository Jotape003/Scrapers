from playwright.sync_api import sync_playwright
from datetime import datetime
from database import init_db, save
from utils import limpar_preco
from pages.Playwright.holidu_home_pw import HomePlaywright
from pages.Playwright.holidu_results_pw import ResultsPlaywright
import time

def executar_cenario(home, cenario, checkin, checkout):
    if cenario == "apenas_cidade":
        return home.search_click()

    if cenario == "com_datas":
        home.select_date(checkin, checkout)
        return home.search_click()

    if cenario == "com_hospedes":
        home.select_person(2)
        return ResultsPlaywright(home.page)

    if cenario == "completo":
        home.select_date(checkin, checkout)
        home.select_person(2)
        return ResultsPlaywright(home.page)

def run(cenario="completo", checkin="04/03/", checkout="06/03/"):
    print(f"\n Cenário: {cenario}")

    start_time = time.time()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        home = HomePlaywright(page)

        page.goto("https://www.holidu.pt/")
        home.accept_cookies()
        home.search_destination("Algarve")

        results = executar_cenario(home, cenario, checkin, checkout)

        if not results.wait_for_results():
            print(f"Nenhum resultado encontrado no cenário {cenario}")
            return

        cards = results.get_cards()
        tempo_total = time.time() - start_time
        print(f"Número de imóveis encontrados: {len(cards)} | Tempo gasto: {tempo_total:.2f} segundos")

        for card in cards:
            try:
                dados_card = results.extract_card_data(card)

                dados = {
                    "id": f"playwright_{dados_card['id_imovel']}",
                    "titulo": dados_card["titulo"],
                    "preco": limpar_preco(dados_card["preco_texto"]),
                    "link": dados_card["link"],
                    "checkin": f"{checkin}2026" if cenario in ["com_datas", "completo"] else "N/A",
                    "checkout": f"{checkout}2026" if cenario in ["com_datas", "completo"] else "N/A",
                    "agora": datetime.now(),
                    "tool": f"Playwright ({cenario})"
                }

                save(dados)
                print(f"{dados['titulo'][:30]}... - €{dados['preco']}")

            except Exception as e:
                print(f"Erro ao processar imóvel: {e}")

        browser.close()


if __name__ == "__main__":
    init_db()
    for cenario in ["apenas_cidade", "com_datas", "com_hospedes", "completo"]:
        run(cenario)