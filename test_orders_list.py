import requests
from config import BASE_URL, TIMEOUT
import allure

@allure.feature('Заказы')
@allure.story('Список заказов')
class TestOrdersList:
    
    @allure.title('Получение списка заказов')
    @allure.description('Проверка, что в тело ответа возвращается список заказов')
    def test_get_orders_list_returns_list(self, create_test_order_for_list):
        
        assert create_test_order_for_list is not None
        
        response = requests.get(
            f'{BASE_URL}/orders',
            timeout=TIMEOUT
        )
        
        assert response.status_code == 200
        assert "orders" in response.json()
        orders = response.json()["orders"]
        assert isinstance(orders, list)
        assert len(orders) > 0
    