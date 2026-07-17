# Сарычева Ирина, 44-я когорта — Финальный проект. Инженер по тестированию плюс

import sender_stand_request


def test_get_order_by_track_returns_200():
    create_order_response = sender_stand_request.create_order()

    assert create_order_response.status_code == 201

    track = create_order_response.json()["track"]

    get_order_response = sender_stand_request.get_order_by_track(track)

    assert get_order_response.status_code == 200