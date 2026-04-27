import requests
import allure
from helpers import generate_random_string, delete_courier_by_login
from config import TIMEOUT
from api_endpoints import ApiEndpoints
from test_data import CourierErrorMessages


@allure.feature('Курьеры')
@allure.story('Создание курьера')
class TestCreateCourier:
    
    @allure.title('Создание курьера - успешный сценарий')
    @allure.description('Проверка, что курьера можно создать с валидными данными')
    def test_create_courier_success(self):
    
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        response = requests.post(
            ApiEndpoints.COURIER,
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        # Очистка
        delete_courier_by_login(login, password)
    
    @allure.title('Создание дубликата курьера - ожидается ошибка')
    @allure.description('Проверка, что нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier_error(self, create_and_delete_courier):
        
        login = create_and_delete_courier["login"]
        password = create_and_delete_courier["password"]
        first_name = create_and_delete_courier["first_name"]
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        response = requests.post(
            ApiEndpoints.COURIER,
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 409
        assert response.json().get("message") == CourierErrorMessages.LOGIN_ALREADY_USED
    
    @allure.title('Создание курьера без поля login')
    @allure.description('Проверка, что запрос возвращает ошибку, если нет поля login')
    def test_create_courier_missing_login(self):
        
        payload = {
            "password": "123456",
            "firstName": "Тест"
        }
        
        response = requests.post(
            ApiEndpoints.COURIER,
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 400
        assert response.json().get("message") == CourierErrorMessages.INSUFFICIENT_DATA_FOR_CREATE
    
    @allure.title('Создание курьера без поля password')
    @allure.description('Проверка, что запрос возвращает ошибку, если нет поля password')
    def test_create_courier_missing_password(self):
        
        payload = {
            "login": generate_random_string(10),
            "firstName": "Тест"
        }
        
        response = requests.post(
            ApiEndpoints.COURIER,
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 400
        assert response.json().get("message") == CourierErrorMessages.INSUFFICIENT_DATA_FOR_CREATE
    
    @allure.title('Создание курьера без поля firstName')
    @allure.description('Проверка, что запрос возвращает успех, даже если нет поля firstName')
    def test_create_courier_missing_firstname(self):
        
        login = generate_random_string(10)
        password = generate_random_string(10)
        
        payload = {
            "login": login,
            "password": password
        }
        
        response = requests.post(
            ApiEndpoints.COURIER,
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        # Очистка
        delete_courier_by_login(login, password)