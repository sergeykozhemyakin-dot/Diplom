import pytest
import allure
from movie_search_page import MovieSearchPage

pytestmark = pytest.mark.api


@pytest.fixture
def movie_api() -> MovieSearchPage:
    return MovieSearchPage()


@allure.epic("Кинопоиск API Тесты")
@allure.feature("Основная функциональность")
@allure.story("Позитивные проверки поиска")
@allure.title("Успешный поиск фильма по названию")
def test_search_by_name(movie_api: MovieSearchPage):
    with allure.step("Выполнить поиск фильма 'Интерстеллар'"):
        response = movie_api.search_movie(query="Интерстеллар", limit=1)

    with allure.step("Проверить статус-код и соответствие названия в ответе"):
        assert response.status_code == 200
        data = response.json()
        assert len(data["docs"]) > 0
        assert data["docs"][0]["name"] == "Интерстеллар"


@allure.story("Позитивные проверки по ID")
@allure.title("Получение подробной информации о фильме по его ID")
def test_search_movie_by_id(movie_api: MovieSearchPage):
    movie_name = "Интерстеллар"
    with allure.step(f"Найти ID для фильма '{movie_name}'"):
        movie_id = movie_api.get_movie_id_by_name(movie_name)

    with allure.step(f"Запросить детали фильма по ID: {movie_id}"):
        response = movie_api.get_movie_by_id(movie_id)
        assert response.status_code == 200

    with allure.step("Проверить корректность данных в карточке фильма"):
        movie_details = response.json()
        assert movie_details["name"] == movie_name
        assert movie_details["id"] == movie_id


@allure.story("Позитивные проверки поиска")
@allure.title("Поиск персоны (режиссера) по имени")
def test_search_person_by_name(movie_api: MovieSearchPage):
    person_name = "Кристофер Нолан"
    with allure.step(f"Выполнить поиск персоны: {person_name}"):
        response = movie_api.search_person(person_name)

    with allure.step("Проверить статус-код и наличие персоны в списке"):
        assert response.status_code == 200
        data = response.json()
        assert len(data["docs"]) > 0
        assert data["docs"][0]["name"] == person_name


@allure.story("Негативные тесты запросов")
@allure.title("Проверка обработки неверного HTTP метода (POST вместо GET)")
def test_request(movie_api: MovieSearchPage):
    with allure.step("Отправить POST запрос на эндпоинт поиска"):
        response = movie_api.post_instead_get(query="Интерстеллар")

    with allure.step("Проверить, что сервер вернул ошибку 404/405"):
        assert response.status_code == 404


@allure.story("Авторизация")
@allure.title("Проверка доступа с невалидным токеном")
@pytest.mark.parametrize("invalid_token", ["invalid-token-123", "null", "1"])
def test_search_with_invalid_token(invalid_token):
    with allure.step(f"Инициализировать API с невалидным токеном: {invalid_token}"):
        bad_api = MovieSearchPage(api_key=invalid_token)

    with allure.step("Выполнить запрос"):
        response = bad_api.search_movie(query="Интерстеллар", page=1, limit=10)

    with allure.step("Проверить, что доступ запрещен (401 Unauthorized)"):
        assert response.status_code == 401
        assert "message" in response.json()


@allure.story("Негативные тесты по ID")
@allure.title("Запрос информации по несуществующему ID фильма")
def test_get_non_existent_movie(movie_api):
    with allure.step("Запросить фильм по ID: 999999999"):
        response = movie_api.get_movie_by_id(movie_id=999999999)

    with allure.step("Проверить, что сервер вернул ошибку 400/404"):
        assert response.status_code == 400


@allure.story("Негативные тесты поиска")
@allure.title("Поиск по заведомо несуществующему названию")
def test_search_empty_query(movie_api):
    with allure.step("Выполнить поиск по строке '321test'"):
        response = movie_api.search_movie(query="321test", page=1, limit=10)

    with allure.step("Проверить, что запрос успешен, но список фильмов пуст"):
        assert response.status_code == 200
        data = response.json()
        assert len(data["docs"]) == 0

    return MovieSearchPage()
