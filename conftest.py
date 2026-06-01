import pytest

from methods.courier_methods import CourierMethods


@pytest.fixture
def courier_data_for_delete():
    data = {
        'login': None,
        'password': None,
        'courier_id': None
    }
    yield data
    # Очистка после теста
    if data['login'] and data['password']:
        courier_methods = CourierMethods()
        # Логинимся, получаем id курьера
        response_data, status_code = courier_methods.login_courier(data['login'], data['password'])
        if response_data and 'id' in response_data:
            courier_id = response_data['id']
            courier_methods.delete_courier(courier_id)
