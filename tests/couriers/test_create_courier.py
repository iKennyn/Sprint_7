from data import CourierData as data_courier
from methods.courier_methods import CourierMethods
import pytest
import allure


class TestCreateCourier:

    @allure.step("Проверка создания курьера")
    def test_create_courier_success(self, courier_data_for_delete):
        courier_methods = CourierMethods()
        courier_data, status_code, courier_params = courier_methods.create_courier()

        # Сохраняем данные для последующего логина и удаления
        courier_data_for_delete['login'] = courier_params['login']
        courier_data_for_delete['password'] = courier_params['password']

        assert (not isinstance(courier_data, str) and status_code == 201
                and courier_data.get('ok')), (
            f'status_code: {status_code}, ok: {courier_data.get("ok")}')


    @pytest.mark.parametrize("login, password, firstname, expected_status, expected_message", [
        (data_courier.COURIER_DATA['login'], data_courier.COURIER_DATA['password'], data_courier.COURIER_DATA['firstName'], 409,
         'Этот логин уже используется. Попробуйте другой.'),
        (data_courier.COURIER_DATA['login'], "", "", 400, 'Недостаточно данных для входа'),
        ("", "", "", 400, 'Недостаточно данных для входа')
    ])
    @allure.step("Проверка неуспешного создания курьера с различными кодами ответа")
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
