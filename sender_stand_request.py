import configuration
import requests 
import data  


# 1-я функция создания нового заказа

def post_new_order(body):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH,
                         json=body)

# Вызов функции post_new_order с телом запроса для создания нового заказа из модуля data
response = post_new_order(data.order_body)


# Определение переменной, содержащей трек-номер заказа из функции Создания заказа
order_track = response.json()["track"]


# 2-я функция для получения данных о заказе трек-номеру

def get_new_order():
    return requests.get(configuration.URL_SERVICE + configuration.GET_ORDER + "?t=" + str(order_track))
