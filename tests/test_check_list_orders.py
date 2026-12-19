import requests
import allure

from constants import GET_ORDERS_URL

@allure.feature("Список заказов")
class TestCheckListOrders:

    @allure.title("Получение списка заказов")
    @allure.description("Проверяем, что в ответе получаем список заказов.")
    def test_check_list_orders(self):

        response = requests.get(GET_ORDERS_URL)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)