import requests
import allure
from config import TIMEOUT
from api_endpoints import ApiEndpoints


@allure.feature('Заказы')
@allure.story('Список заказов')
class TestOrdersList:
    
    @allure.title('Получение списка заказов')
    @allure.description('Проверка, что в тело ответа возвращается список заказов')
    def test_get_orders_list_returns_list(self, create_and_delete_courier):
        # Создаем заказ через API напрямую для теста
        response_create = requests.post(
            ApiEndpoints.ORDERS,
            json={
                "firstName": "Тест",
                "lastName": "Тестов",
                "address": "Москва, ул. Тестовая, д.1",
                "metroStation": 4,
                "phone": "+79001234567",
                "rentTime": 5,
                "deliveryDate": "2024-12-31",
                "comment": "Тестовый заказ"
            },
            timeout=TIMEOUT
        )
        
        track = response_create.json().get("track")
        
        response = requests.get(
            ApiEndpoints.ORDERS,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 200
        assert "orders" in response.json()
        orders = response.json()["orders"]
        assert isinstance(orders, list)
        assert len(orders) > 0
    