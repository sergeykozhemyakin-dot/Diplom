import requests
from config import Config
from requests import Response
from typing import Any
import allure


class MovieSearchPage:
    def __init__(self, api_key: str = Config.X_API_KEY) -> None:
        self.base_url = f"{Config.BASE_URL}"
        self.headers = {"X-API-KEY": api_key, "accept": "application/json"}

    @allure.step("Поиск фильма по названию: {query}")
    def search_movie(self, query: str, page: int = 1, limit: int = 10) -> Response:
        """Метод для поиска фильма по названию
        :param query: Строка поискового запроса.
        :param page: Номер страницы (по умолчанию 1).
        :param limit: Количество результатов (по умолчанию 10).
        :return: Объект Response.

        """
        params = {"query": query, "page": page, "limit": limit}
        url: str = f"{Config.BASE_URL}/movie/search"
        response = requests.get(url, headers=self.headers, params=params)
        return response

    @allure.step("Получение  ID фильма : {movie_name}")
    def get_movie_id_by_name(self, movie_name: str) -> int:
        """Находит фильм и возвращает его ID
        :param movie_name: Название фильма для поиска.
        :return: ID фильма (целое число).
        """
        response = self.search_movie(query=movie_name, limit=1)
        data = response.json()
        return data["docs"][0]["id"]

    @allure.step("Получение информации о фильме по ID: {movie_id}")
    def get_movie_by_id(self, movie_id: int) -> Response:
        """
        Метод для получения информации о фильме
        по его ID.
        :param movie_id: Уникальный идентификатор фильма.
        :return: Объект Response


        """
        url = f"{Config.BASE_URL}/movie/{movie_id}"
        response = requests.get(url, headers=self.headers)
        return response

    @allure.step("Поиск персоны по имени:{name}")
    def search_person(self, name: str, page: int = 1, limit: int = 10) -> Response:
        """
        Поиск актеров, режиссеров и т д по имени.
        :param name: Имя персоны.
            :param page: Номер страницы.
            :param limit: Количество элементов.
            :return: Объект Response.

        """
        url: str = f"{Config.BASE_URL}/person/search"
        params: dict[str, Any] = {"query": name, "page": page, "limit": limit}

        response = requests.get(url, headers=self.headers, params=params)
        return response

    def post_instead_get(self, query: str, page: int = 1, limit: int = 10) -> Response:
        """Тест: метод POST вместо метода GET
        :param query: Строка поискового запроса.
        :param page: Номер страницы (по умолчанию 1).
        :param limit: Количество результатов (по умолчанию 10).
        :return: Объект Response.

        """
        params = {"query": query, "page": page, "limit": limit}
        url: str = f"{Config.BASE_URL}/movie/search"
        response = requests.post(url, headers=self.headers, params=params)
        return response
