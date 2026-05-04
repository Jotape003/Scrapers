from pages.Playwright.holidu_results_pw import ResultsPlaywright

class HomePlaywright:
    def __init__(self, page):
        ''' Constructor da Home '''
        self.page = page

        # botões
        self.btn_cookies_accept = page.get_by_test_id("CookiesCheckbox__SaveAllButton")
        self.btn_search = page.get_by_test_id("Searchbar__SearchButton")
        self.btn_apply_person = page.get_by_test_id("ApplyButtonPersonPicker")

        # inputs dos campos
        self.input_destination = page.get_by_test_id("Searchbar__DestinationInput")
        self.input_checkin = page.get_by_test_id("Searchbar__CalendarInput").first
        self.input_checkout = page.get_by_test_id("Searchbar__CalendarInput").nth(1)
        self.input_person = page.get_by_test_id("Searchbar__PersonPickerInput")

        # resultados
        self.cards_results = page.locator(".OfferItem")

    def accept_cookies(self):
        ''' Tentando aceitar os cookies '''
        try: 
            self.btn_cookies_accept.click(timeout=2000)
        except Exception: 
            print(f"Botão não encontrado ou já aceito")
    
    def search_destination(self, destino):
        ''' Busca o destino '''
        self.input_destination.first.click()
        self.input_destination.first.fill(destino)

        self.page.get_by_role("button", name=destino).first.click()

    def select_date(self, data_checkin, data_checkout):
        ''' Seleciona datas '''
        self.input_checkin.click()
        date_in = self.page.get_by_role("button", name=data_checkin)
        date_in.wait_for(state="visible")
        date_in.click()

        date_off = self.page.get_by_role("button", name=data_checkout)
        date_off.wait_for(state="visible")
        date_off.click()

    def select_person(self, adultos):
        ''' Seleciona a quantidade de hóspedes '''
        self.page.locator("body").click()
        self.input_person.first.click()
        
        btn_increase = self.page.get_by_role("button", name="Aumentar número de adultos")
        
        btn_increase.wait_for(state="visible")

        for _ in range(adultos):
            btn_increase.click()
            
        self.btn_apply_person.click()
            
    def search_click(self):
        ''' Clica no botão de pesquisar quando necessário '''
        self.btn_search.first.click()
        return ResultsPlaywright(self.page)

