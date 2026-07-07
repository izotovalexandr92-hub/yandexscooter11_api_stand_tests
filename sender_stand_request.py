import configuration
import requests 
import data  


# 1-я функция создания нового заказа
def create_order():
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH,
        json=data.order_body
    )

# 2-я функция для получения данных о заказе трек-номеру
def get_order_by_track(track):
    return requests.get(
        configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH,
        params={"t": track}
    )