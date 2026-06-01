from methods.order_methods import OrderMethods
import allure


class TestGetOrders:
    @allure.step("Проверка получения списка всех заказов")
    def test_get_order_success(self):
        orders_data, orders_status_code = OrderMethods().get_orders()
        assert (isinstance(orders_data, dict) and orders_status_code == 200
                and orders_data.get('orders') is not None and len(orders_data.get('orders')) > 1), (
            f'status_code: {orders_status_code}, orders: {orders_data.get("orders")}'
        )

    @allure.step("Проверка получения заказа конкретного курьера")
    def test_get_orders_by_courier_id(self):
        orders_data, orders_status_code = OrderMethods().get_orders(params={'courierId': 2196})
        assert (isinstance(orders_data, dict) and orders_status_code == 200
                and orders_data.get('orders') is not None
                and 20 in [order.get('id') for order in orders_data['orders']]), (
            f'status_code: {orders_status_code}, заказ с id 20 не найден'
        )
