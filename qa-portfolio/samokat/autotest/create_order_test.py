import sender_stand_request

# Тест: создание заказа и получение его по треку
def test_create_order_and_get_by_track():
    # Создаем новый заказ
    response = sender_stand_request.post_new_order()
    # Проверяем, что заказ успешно создан (код 201)
    assert response.status_code == 201
    
    # Достаем трек-номер из ответа
    track = response.json()["track"]
    
    # Получаем заказ по треку
    get_response = sender_stand_request.get_order_by_track(track)
    # Проверяем, что заказ успешно найден (код 200)
    assert get_response.status_code == 200

if __name__ == "__main__":
    test_create_order_and_get_by_track()
