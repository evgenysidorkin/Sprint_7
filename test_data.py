# test_data.py
from config import BASE_URL


class CourierData:
    """Тестовые данные для курьеров"""
    
    # Используем уникальные данные, чтобы избежать конфликтов
    @staticmethod
    def get_valid_courier_data():
        from helpers import generate_random_string
        return {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
    
    MISSING_LOGIN = {
        "password": "123456",
        "firstName": "Тестовый"
    }
    
    MISSING_PASSWORD = {
        "login": "test_courier",
        "firstName": "Тестовый"
    }
    
    MISSING_FIRSTNAME = {
        "login": "test_courier",
        "password": "123456"
    }
    
    LOGIN_DATA = {
        "login": "test_courier",
        "password": "123456"
    }
    
    WRONG_LOGIN = {
        "login": "wrong_login",
        "password": "123456"
    }
    
    WRONG_PASSWORD = {
        "login": "test_courier",
        "password": "wrong_password"
    }


class OrderColors:
    """Цвета для заказа"""
    
    BLACK = ["BLACK"]
    GREY = ["GREY"]
    BOTH = ["BLACK", "GREY"]
    NONE = []


class ApiEndpoints:
    """API эндпоинты"""
    
    COURIER = f'{BASE_URL}/courier'
    COURIER_LOGIN = f'{BASE_URL}/courier/login'
    ORDERS = f'{BASE_URL}/orders'
    CANCEL_ORDER = f'{BASE_URL}/orders/cancel'