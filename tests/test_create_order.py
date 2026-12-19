import requests
import pytest
import allure


from constants import CREATE_ORDER_URL

@allure.feature("Создание заказа")
class TestCreateOrder:

    @pytest.mark.parametrize(
        "color",
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            None
        ]
    )
    @allure.title("Создание заказа с различными значениями параметра color")
    @allure.description("Проверяем, что можно создать заказ с заполненным или пустым параметром color.")
    def test_create_order(self, color, order_for_cleanup):

        order_data = {
            "firstName": "Петрова",
            "lastName": "Анна",
            "address": "Москва, ул Правды, д. 1",
            "metroStation": 29,
            "phone": "+7 999 999 99 99",
            "rentTime": 3,
            "deliveryDate": "2026-12-26",
            "comment": "Код от домофона 1234"
        }

        if color:
            order_data["color"] = color

        response = requests.post(CREATE_ORDER_URL, json=order_data)

        if response.status_code == 201 and "track" in response.json():
            order_for_cleanup.append(response.json()["track"])

        assert response.status_code == 201
        assert "track" in response.json()
