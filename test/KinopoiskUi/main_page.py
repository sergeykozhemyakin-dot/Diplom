from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    SEARCH = (By.XPATH, '//input[@name="kp_query"]')
    TICKET = (By.XPATH, '//a[@href="/lists/movies/movies-in-cinema/"]')
    H1 = (By.XPATH, '//h1[@class="styles_title__9HPZ9"]')
    MOST_WANTED_FIRST = (By.XPATH, '//div[contains(@class, "most_wanted")]//a[1]')
    SEARCH_RESULT = (By.XPATH, '//a[contains(@href, "/film/")]//span[contains(text(), "Интерстеллар")]')
    FILM_TITLE = (By.XPATH, '//span[@data-tid="75209b22"]')
    FIRST_SEARCH_RESULT = (By.XPATH, '//p[@class="name"]/a[contains(@class, "js-serp-metrika")]')
    FILM_NAME_IN_RESULTS = (By.XPATH, '//p[@class="name"]/a[contains(@class, "js-serp-metrika")]')
    NO_RESULTS = (By.XPATH, '//h2[contains(text(), "ничего не найдено")]'
                  )

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        """Открывает главную страницу и ждёт загрузки поля поиска"""
        self.driver.get("https://kinopoisk.ru")
        self.wait.until(EC.presence_of_element_located(self.SEARCH))
        return self

    def search(self, query: str):
        """Выполняет поиск по запросу"""
        search_input = self.wait.until(EC.presence_of_element_located(self.SEARCH))
        search_input.clear()
        search_input.send_keys(query)
        search_input.send_keys(Keys.ENTER)
        return self

    def move_to_ticket(self):
        """Кликает по ссылке 'Билеты в кино'"""
        self.wait.until(EC.presence_of_element_located(self.TICKET)).click()
        return self

    def get_text_H1(self):
        """Возвращает текст заголовка H1"""
        text = self.wait.until(EC.presence_of_element_located(self.H1)).text
        return text

    def get_first_search_result_text(self) -> str:
        """Возвращает текст первого результата поиска"""
        film_link = self.wait.until(EC.presence_of_element_located(self.FILM_NAME_IN_RESULTS))
        return film_link.text

    def get_no_results_message(self) -> str:
        """Возвращает текст сообщения об отсутствии результатов"""

        wait_long = WebDriverWait(self.driver, 20)
        message = wait_long.until(EC.presence_of_element_located(self.NO_RESULTS))
        return message.text

    def search_film(self, film_name: str) -> str:
        """Ищет фильм и возвращает текст первого результата"""
        self.open()
        self.search(film_name)
        return self.get_first_search_result_text()

    def search_invalid_query(self, query: str) -> str:
        """Ищет по невалидному запросу и возвращает сообщение об ошибке"""
        self.open()
        self.search(query)
        return self.get_no_results_message()
