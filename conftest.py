import pytest
import requests
from helpers import register_new_courier_and_return_login_password, delete_courier_by_login, cancel_order, create_order
from config import BASE_URL, TIMEOUT

# Создание курьера и удаление его после теста
@pytest.fixture
def create_and_delete_courier():
    
    courier_data = register_new_courier_and_return_login_password()
    
    if not courier_data:
        yield None
        return
    
    login, password, first_name = courier_data
    yield {"login": login, "password": password, "first_name": first_name}
    
    # Удаляем курьера после теста
    delete_courier_by_login(login, password)

# Создание заказа и возврат его track, после теста отмена заказа
@pytest.fixture
def create_order_and_return_track():
    
    response = create_order()
    
    if response.status_code == 201:
        track = response.json().get("track")
        yield track
        
        # Отмена заказа после теста
        if track:
            cancel_order(track)
    else:
        yield None

# Создание заказа с указанными цветами и возвращение track
@pytest.fixture
def create_order_with_colors(request):
    
    color = getattr(request, 'param', None)
    response = create_order(color)
    
    if response.status_code == 201:
        track = response.json().get("track")
        yield track
        
        # Отмена заказа после теста
        if track:
            cancel_order(track)
    else:
        yield None

# Создание тестоввого заказа для проверки списка заказов
@pytest.fixture
def create_test_order_for_list():
    
    response = create_order()
    
    if response.status_code == 201:
        track = response.json().get("track")
        yield track
        
        # Отмена заказа после теста
        if track:
            cancel_order(track)
    else:
        yield None