import data
from methods.courier_methods import CourierMethods
import pytest
import allure


class TestCreateCourier:

    @allure.step("Проверка создания корректного заказа")
    def test_create_courier_success(self, courier):
        courier_data, status_code, courier_params = courier
        assert (not isinstance(courier_data, str) and status_code == 201
                and courier_data.get('ok')), (
            f'status_code: {status_code}, ok: {courier_data.get("ok")}')

    @pytest.mark.parametrize("login, password, firstname, expected_status, expected_message", [
        (data.COURIER_DATA['login'], data.COURIER_DATA['password'], data.COURIER_DATA['firstName'], 409,
         'Этот логин уже используется. Попробуйте другой.'),
        (data.COURIER_DATA['login'], "", "", 400, 'Недостаточно данных для входа'),
        ("", "", "", 400, 'Недостаточно данных для входа')
    ])
    @allure.step("Проверка неуспешного создания заказа с различными кодами ответа")
    @allure.title("Создание курьера - {expected_status} - {expected_message}")
    def test_create_courier_failure(self, login, password, firstname, expected_status, expected_message):
        courier_data, status_code, _ = CourierMethods().create_courier(params = {
        "login": login,
        "password": password,
        "firstName": firstname
    })
        assert (not isinstance(courier_data, str) and status_code == expected_status
                and courier_data.get('message')), (
            f'status_code: {status_code}, message: {courier_data.get("message")}')
