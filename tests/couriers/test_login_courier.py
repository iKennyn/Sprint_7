from methods.courier_methods import CourierMethods
from data import CourierData as data_courier
import pytest
import allure


class TestLoginCourier:

    @pytest.mark.parametrize("login, password, expected_status, expected_field, expected_message", [
        (data_courier.COURIER_DATA['login'], data_courier.COURIER_DATA['password'], 200, 'id', None),
        ('username', '123', 404, 'message', 'Учетная запись не найдена'),
        ('', '123', 400, 'message', 'Недостаточно данных для входа'),
        ('test', '', 400, 'message', 'Недостаточно данных для входа'),
        ('', '', 400, 'message', 'Недостаточно данных для входа'),
    ])
    @allure.step("Проверка логина курьера")
    @allure.title("Логин курьера - {expected_status} - {expected_message}")
    def test_login_courier(self, login, password, expected_status, expected_field, expected_message):
        courier_methods = CourierMethods()
        login_data, status_code = courier_methods.login_courier(login, password)

        assert (not isinstance(login_data, str) and status_code == expected_status
                and login_data.get(expected_field)), (
            f'status_code: {status_code}, {expected_field}: {login_data.get(expected_field)}')
