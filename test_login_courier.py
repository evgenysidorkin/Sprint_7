import pytest
import requests
from helpers import register_new_courier_and_return_login_password, delete_courier_by_login
from config import BASE_URL, TIMEOUT
import allure

@allure.feature('Курьеры')
@allure.story('Авторизация курьера')
class TestLoginCourier:
    
    @allure.title('Авторизация курьера - успешный вход')
    @allure.description('Проверка, что курьер может авторизоваться с валидными данными')
    def test_login_courier_success(self, create_and_delete_courier):
        
        assert create_and_delete_courier is not None
        
        payload = {
            "login": create_and_delete_courier["login"],
            "password": create_and_delete_courier["password"]
        }
        
        response = requests.post(
            f'{BASE_URL}/courier/login',
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 200
        assert "id" in response.json()
    
    @allure.title('Авторизация без поля login')
    @allure.description('Проверка, что запрос возвращает ошибку, если нет поля login')
    def test_login_missing_login(self):

        payload = {
            "password": "123456"
        }
        
        response = requests.post(
            f'{BASE_URL}/courier/login',
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для входа"

    @allure.title('Авторизация с пустым паролем')
    @allure.description('Проверка, что запрос возвращает ошибку, если пароль пустой')
    def test_login_missing_password(self):

        payload = {
            "login": "test_login",
            "password": ""
        }

        response = requests.post(
            f'{BASE_URL}/courier/login',
            json=payload,
            timeout=TIMEOUT
        )

        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для входа"

    @allure.title('Авторизация с неверным логином')
    @allure.description('Проверка, что возвращается ошибка при неправильном логине')
    def test_login_wrong_login(self):
        
        payload = {
            "login": "nonexistent_login",
            "password": "123456"
        }
        
        response = requests.post(
            f'{BASE_URL}/courier/login',
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"
    
    @allure.title('Авторизация с неверным паролем')
    @allure.description('Проверка, что возвращается ошибка при неправильном пароле')
    def test_login_wrong_password(self, create_and_delete_courier):
    
        assert create_and_delete_courier is not None
        
        payload = {
            "login": create_and_delete_courier["login"],
            "password": "wrong_password"
        }
        
        response = requests.post(
            f'{BASE_URL}/courier/login',
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"
    
    @allure.title('Авторизация несуществующего пользователя')
    @allure.description('Проверка, что возвращается ошибка при авторизации несуществующего пользователя')
    def test_login_nonexistent_user(self):
        
        payload = {
            "login": "user_does_not_exist_12345",
            "password": "password123"
        }
        
        response = requests.post(
            f'{BASE_URL}/courier/login',
            json=payload,
            timeout=TIMEOUT
        )
        
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"