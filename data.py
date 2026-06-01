from datetime import datetime


date = datetime.now()

class CourierData:

    COURIER_DATA = {
        "login": "rsharkov",
        "password": "123456",
        "firstName": "Roman"
    }

class OrderData:
    ORDER_DATA = {
        "firstName": "Иван",
        "lastName": "Иванов",
        "address": "Москва, ул. Беломорская, д10к3",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": date.strftime('%Y-%m-%d'),
        "comment": "Комментарий к заказу 1",
        "color": [
            "BLACK"
        ]
      }
