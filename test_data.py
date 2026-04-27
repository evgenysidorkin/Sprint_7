from config import BASE_URL
from helpers import generate_random_string

class CourierData:

    # Используем уникальные данные, чтобы избежать конфликтов
    @staticmethod
    def get_valid_courier_data():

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
    
    BLACK = ["BLACK"]
    GREY = ["GREY"]
    BOTH = ["BLACK", "GREY"]
    NONE = []

# Тексты сообщений об ошибках
class CourierErrorMessages:
    LOGIN_ALREADY_USED = "Этот логин уже используется"
    INSUFFICIENT_DATA_FOR_CREATE = "Недостаточно данных для создания учетной записи"
    INSUFFICIENT_DATA_FOR_LOGIN = "Недостаточно данных для входа"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"