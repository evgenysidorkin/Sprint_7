import pytest
import requests
from helpers import register_new_courier_and_return_login_password, delete_courier_by_login
from config import BASE_URL, TIMEOUT

# Создание курьера и удаление его после теста
@pytest.fixture
def create_and_delete_courier():
    courier_data = register_new_courier_and_return_login_password()
    
    login, password, first_name = courier_data
    yield {"login": login, "password": password, "first_name": first_name}
    
    # Удаляем курьера после теста
    delete_courier_by_login(login, password)