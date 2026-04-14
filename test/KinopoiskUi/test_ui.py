from test.KinopoiskUi.main_page import MainPage
import allure


@allure.epic("Кинопоиск UI Тесты")
@allure.feature("Основная функциональность")
@allure.story("Открытие главной страницы")
@allure.title("Проверка заголовка главной страницы")
@allure.severity(allure.severity_level.BLOCKER)
def test_kinopoisk_open(driver):
    main_page = MainPage(driver)
    with allure.step("Открыть главную страницу Кинопоиска"):
        main_page.open()
    with allure.step("Проверить наличие слова 'Кинопоиск' в title страницы"):
        assert "Кинопоиск" in driver.title


@allure.story("Навигация")
@allure.title("Переход в раздел покупки билетов")
def test_move_to_ticket(driver):
    main_page = MainPage(driver)
    main_page.open()
    main_page.move_to_ticket()
    with allure.step("Проверить заголовок страницы билетов"):
        assert main_page.get_text_H1() == "Билеты в кино"


def test_find_film_by_title(driver):
    """Позитивный тест — поиск фильма 'Интерстеллар'"""
    main_page = MainPage(driver)
    title = "Интерстеллар"
    result_text = main_page.search_film("Интерстеллар")
    with allure.step(f"Проверить, что в результатах найден '{title}'"):
        assert result_text == title


@allure.story("Поиск")
@allure.title("Поиск фильма по английскому названию")
def test_search_by_english_title(driver):
    """Поиск по английскому названию"""
    main_page = MainPage(driver)
    result_text = main_page.search_film("Interstellar")
    title = "Интерстеллар"
    with allure.step(f"Проверить, что по запросу найдена карточка '{title}'"):
        assert title == result_text


@allure.story("Поиск")
@allure.title("Поиск несуществующего фильма ")
def test_search_nonexistent_movie(driver):
    """Негативный тест — поиск несуществующего фильма"""
    main_page = MainPage(driver)

    message = main_page.search_invalid_query("фывфывфывапвапвап")
    text = "К сожалению, по вашему запросу ничего не найдено..."
    with allure.step("Проверить отображение сообщения о пустом результате"):
        assert text == message


@allure.story("Поиск")
@allure.title("Поиск по спецсимволам")
def test_search_with_special_characters(driver):
    """Негативный тест — поиск по спецсимволам"""
    main_page = MainPage(driver)
    text = "К сожалению, по вашему запросу ничего не найдено..."
    message = main_page.search_invalid_query(")()(;№;№")
    with allure.step("Проверить реакцию системы на спецсимволы"):
        assert text == message
