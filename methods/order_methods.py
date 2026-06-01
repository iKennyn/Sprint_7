import json
import requests
import allure
from urls import BASE_URL, ORDERS_URL


class OrderMethods:
    def __init__(self):
        self.url = self.url = f'{BASE_URL}{ORDERS_URL}'

    @allure.step("POST Запрос создание заказа /api/v1/orders")
    def post_orders(self, params=None):
        response = requests.post(self.url, json=params)
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("GET Запрос получение заказа /api/v1/orders")
    def get_orders(self, params=None):
        response = requests.get(self.url, params=params)
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
