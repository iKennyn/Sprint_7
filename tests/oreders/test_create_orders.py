import copy
import allure
from data import OrderData as data_order
from methods.order_methods import OrderMethods
import pytest


class TestCreateOrders:
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    @allure.step("Проверка создания заказа с различными цветами самоката")
    def test_create_order_success(self, color):
        order_data = copy.deepcopy(data_order.ORDER_DATA)
        # Меняем цвет
        order_data["color"] = color
        orders_data, orders_status_code = OrderMethods().post_orders(order_data)
        assert (not isinstance(orders_data, str) and orders_status_code == 201
                and orders_data.get('track')), (
            f'status_code: {orders_status_code}, track: {orders_data.get("track")}'
        )
