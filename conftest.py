import pytest

from methods.courier_methods import CourierMethods


@pytest.fixture
def courier():
    courier_methods = CourierMethods()
    courier_data, status_code, courier_params = courier_methods.create_courier()
    login_data, login_status = courier_methods.login_courier(courier_params['login'], courier_params['password'])
    courier_id = login_data.get('id')
    yield courier_data, status_code, courier_params
    courier_methods.delete_courier(courier_id)