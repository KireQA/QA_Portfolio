import requests
import configuration
import data

# Функция создает новый заказ через API и возвращает ответ сервера
def post_new_order():
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH,
        json=data.order_body
    )

# Функция запрашивает заказ по трек-номеру и возвращает ответ сервера
def get_order_by_track(track):
    return requests.get(
        configuration.URL_SERVICE + configuration.GET_ORDER_PATH,
        params={"t": track}
    )
