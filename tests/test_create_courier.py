import random
import requests
import pytest
import allure

from constants import CREATE_COURIER_URL
from data import (
    CREATE_COURIER_DATA_WITHOUT_LOGIN,
    CREATE_COURIER_DATA_WITHOUT_PASSWORD,
    CREATE_COURIER_DATA_WITH_EMPTY_LOGIN,
    CREATE_COURIER_DATA_WITH_EMPTY_PASSWORD
)

@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    @allure.description("Проверяем, что при передаче корректных данных курьер успешно создаётся.")
    def test_create_courier_success(self, courier_for_cleanup):

        login = "courier" + str(random.randint(10000, 99999))
        password = "testpassword123"

        payload = {
            "login": login,
            "password": password,
            "firstName": "Test"
        }

        response = requests.post(CREATE_COURIER_URL, data=payload)
        
        courier_for_cleanup.extend([login, password])

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Создание курьера с повторяющимся логином")
    @allure.description("Проверяем, что нельзя создать второго курьера с ранее зарегистрированным логином.")
    def test_create_courier_with_existing_login(self, courier):

        login = courier[0]
        password = courier[1]
        first_name = courier[2]

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        response = requests.post(CREATE_COURIER_URL, data=payload)

        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @pytest.mark.parametrize(
    "payload",
    [
        CREATE_COURIER_DATA_WITHOUT_LOGIN,
        CREATE_COURIER_DATA_WITHOUT_PASSWORD,
        CREATE_COURIER_DATA_WITH_EMPTY_LOGIN,
        CREATE_COURIER_DATA_WITH_EMPTY_PASSWORD
    ]
    )
    @allure.title("Создание курьера без обязательного поля")
    @allure.description("Проверяем, что при отсутствии или пустом значении логина/пароля сервер возвращает ошибку.")
    def test_create_courier_without_required_field(self, payload):

        response = requests.post(CREATE_COURIER_URL, data=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"