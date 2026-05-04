from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ResultsPageSelenium:
    def __init__(self, driver):
        self.driver = driver
        self.cards = (By.CSS_SELECTOR, ".OfferItem")
        
        self.card_title = '[data-elem-tracking-id="TITLE"]'
        self.card_price = '[data-testid="Offer__TotalPrice"]'

    def wait_for_results(self, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(self.cards)
        )
    
    def scroll_to_load_results(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def get_cards(self):
        return self.driver.find_elements(*self.cards)

    def extract_card_data(self, card):
        """Extrai os dados de um único card"""
        return {
            "id_imovel": card.get_attribute("data-offer-id"),
            "titulo": card.find_element(By.CSS_SELECTOR, self.card_title).text,
            "preco": card.find_element(By.CSS_SELECTOR, self.card_price).text,
            "link": card.find_element(By.TAG_NAME, "a").get_attribute("href")
        }
    
    def wait_for_more_cards(self, previous_count, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.find_elements(*self.cards)) > previous_count
        )

    def scroll_and_wait_for_more_results(self):
        initial_count = len(self.get_cards())
        self.scroll_to_load_results()
        self.wait_for_more_cards(initial_count)

