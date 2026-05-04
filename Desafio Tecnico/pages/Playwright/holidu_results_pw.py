from playwright.sync_api import TimeoutError

class ResultsPlaywright:
    def __init__(self, page):
        self.page = page
        self.cards = page.locator(".OfferItem")

    def wait_for_results(self, timeout=10000):
        try:
            self.cards.first.wait_for(timeout=timeout)
            return True
        except TimeoutError:
            return False

    def get_cards(self):
        return self.cards.all()

    def get_results_count(self):
        return self.cards.count()

    def extract_card_data(self, card):
        id_imovel = card.get_attribute("data-offer-id")
        titulo = card.locator('[data-elem-tracking-id="TITLE"]').inner_text()
        preco_texto = card.locator('[data-testid="Offer__TotalPrice"]').inner_text()
        link = card.locator("a").get_attribute("href")

        return {
            "id_imovel": id_imovel,
            "titulo": titulo,
            "preco_texto": preco_texto,
            "link": link
        }
