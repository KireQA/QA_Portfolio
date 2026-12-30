from datetime import date, timedelta

order_body = {
    "firstName": "Иван",
    "lastName": "Иванов",
    "address": "Москва, ул. Тестовая, 1",
    "metroStation": 4,
    "phone": "+79990000000",
    "rentTime": 3,
    "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
    "comment": "Позвонить заранее",
    "color": ["BLACK"]
}
