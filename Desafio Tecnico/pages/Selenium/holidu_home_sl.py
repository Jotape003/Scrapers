from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class HomeSelenium:
    def __init__(self, driver):
        ''' Constructor da Home '''
        self.driver = driver
        
        # botões
        self.btn_cookies_accept = (By.CSS_SELECTOR, '[data-testid="CookiesCheckbox__SaveAllButton"]')
        self.btn_search = (By.CSS_SELECTOR, '[data-testid="Searchbar__SearchButton"]')
        self.btn_apply_person = (By.CSS_SELECTOR, '[data-testid="ApplyButtonPersonPicker"]')

        # inputs dos campos
        self.input_destination = (By.CSS_SELECTOR, '[data-testid="Searchbar__DestinationInput"]')
        self.input_checkin = (By.CSS_SELECTOR, '[data-testid="Searchbar__CalendarInput"]')
        self.input_checkout = (By.CSS_SELECTOR, '[data-testid="Searchbar__CalendarInput"]')
        self.input_person = (By.CSS_SELECTOR, '[data-testid="Searchbar__PersonPickerInput"]')

        # resultados
        self.cards_results = (By.CSS_SELECTOR, ".OfferItem")

    def _wait_to_click(self, locator, timeout=10):
        ''' Espera o elemento ser clicável '''
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        return element

    def _wait_to_fill(self, locator, text, timeout=10):
        ''' Espera o elemento ser clicável, clica e preenche '''
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        element.clear()
        element.send_keys(text)
        return element

    def accept_cookies(self):
        ''' Tentando aceitar os cookies '''
        try:
            self._wait_to_click(self.btn_cookies_accept, timeout=5)
        except Exception:
            print(f"Botão de cookies não encontrado ou já aceito")

    def search_destination(self, destino):
        ''' Busca o destino '''
        self._wait_to_fill(self.input_destination, destino)

        sugestao = (By.XPATH, f"//button[contains(., '{destino}')]")

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(sugestao)
        ).click()

    def select_date(self, data_checkin, data_checkout):
        ''' Seleciona datas '''
        self._wait_to_click(self.input_checkin)
        
        path_checkin = (By.XPATH, f"//*[contains(@aria-label, '{data_checkin}')]")

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(path_checkin)
        ).click()

        path_checkout = (By.XPATH, f"//*[contains(@aria-label, '{data_checkout}')]")

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(path_checkout)
        ).click()

    def select_person(self, adultos):
        ''' Seleciona a quantidade de hóspedes '''
        self.driver.find_element(By.TAG_NAME, "body").click()

        self._wait_to_click(self.input_person)

        btn_aumentar = (By.XPATH, "//*[contains(@aria-label, 'Aumentar')]")

        for _ in range(adultos):
            self._wait_to_click(btn_aumentar)

        self._wait_to_click(self.btn_apply_person)

    def search_click(self):
        ''' Clica no botão de pesquisar '''
        self._wait_to_click(self.btn_search)
            