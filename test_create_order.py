import pytest
import requests
from helpers import create_order, cancel_order
from config import BASE_URL, TIMEOUT
import allure

@allure.feature('Заказы')
@allure.story('Создание заказа')
class TestCreateOrder:
    
    @allure.title('Создание заказа с разными цветами')
    @allure.description('Проверка создания заказа с различными комбинациями цветов')
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_colors(self, color):
        
        response = create_order(color)
        
        assert response.status_code == 201
        assert "track" in response.json()
        
        # Очистка: отменяем заказ
        track = response.json().get("track")
        cancel_order(track)
    
    @allure.title('Создание заказа без указания цвета')
    @allure.description('Проверка, что можно создать заказ не указывая цвет')
    def test_create_order_without_color(self):
        
        response = create_order()
        
        assert response.status_code == 201
        assert "track" in response.json()
        
        # Очистка
        track = response.json().get("track")
        cancel_order(track)
    
    @allure.title('Проверка наличия track в ответе')
    @allure.description('Тест проверяет, что тело ответа содержит track ')
    def test_create_order_returns_track(self):
        
        response = create_order(["BLACK"])
        
        assert response.status_code == 201
        track = response.json().get("track")
        assert track is not None
        assert isinstance(track, int)
        
        # Очистка
        cancel_order(track)
    