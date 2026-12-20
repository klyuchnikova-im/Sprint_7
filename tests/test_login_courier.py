import requests
import pytest
import allure

from constants import LOGIN_COURIER_URL
from data import (
    LOGIN_COURIER_DATA_WITH_WRONG_LOGIN,
    LOGIN_COURIER_DATA_WITHOUT_LOGIN,
    LOGIN_COURIER_DATA_WITHOUT_PASSWORD
)

@allure.feature("Авторизация курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    @allure.description("Проверяем, что при передаче корректных данных курьер успешно авторизован.")
    def test_login_courier_success(self, courier):

        login = courier[0]
        password = courier[1]

        payload = {
            "login": login,
            "password": password
        }

        response = requests.post(LOGIN_COURIER_URL, data=payload)

        assert response.status_code == 200
        assert "id" in response.json()
    
    @allure.title("Авторизация с несуществующим логином")
    @allure.description("Проверяем, что нельзя авторизовать курьера, если использован неправильный логин.")
    def test_login_courier_with_wrong_login(self):

        response = requests.post(LOGIN_COURIER_URL, data=LOGIN_COURIER_DATA_WITH_WRONG_LOGIN)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
    
    @allure.title("Авторизация с неправильным паролем")
    @allure.description("Проверяем, что нельзя авторизовать курьера, если использован неправильный пароль.")    
    def test_login_courier_with_wrong_password(self, courier):

        payload = {
            "login": courier[0],
            "password": "wrongpassword123"
        }

        response = requests.post(LOGIN_COURIER_URL, data=payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
        
    @pytest.mark.parametrize(
    "payload",
    [
        LOGIN_COURIER_DATA_WITHOUT_LOGIN,
        LOGIN_COURIER_DATA_WITHOUT_PASSWORD
    ]
    )
    @allure.title("Авторизация без обязательного поля")
    @allure.description("Проверяем, что нельзя авторизовать курьера при отсутствии логина или пароля.") 
    def test_login_courier_without_required_field(self, payload):

        response = requests.post(LOGIN_COURIER_URL, data=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"
