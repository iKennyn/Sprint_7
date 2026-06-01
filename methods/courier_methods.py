import json
import random
import string
import allure

from urls import BASE_URL, COURIERS_URL
import requests


class CourierMethods:
    def __init__(self):
        self.url = f'{BASE_URL}{COURIERS_URL}'

    @allure.step("POST Запрос создания курьера /api/v1/courier")
    def create_courier(self, params=None):
        if params is None:
            params = self.generate_courier_data()
        response = requests.post(self.url, json=params)
        try:
            return response.json(), response.status_code, params
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("GET Запрос логина курьера /api/v1/courier/login")
    def login_courier(self, login, password):
        response = requests.post(f'{self.url}/login', json={
            'login': login, 'password': password})
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("DELETE Запрос удаления курьера /api/v1/courier/:id")
    def delete_courier(self, courier_id):
        response = requests.delete(f'{self.url}/{courier_id}')
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code,


    @staticmethod
    @allure.step("Рандомная генерация курьера")
    def generate_courier_data():
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(10))
            return random_string

        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)

        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        return payload
