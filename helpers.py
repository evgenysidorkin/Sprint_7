import requests
import random
import string
from config import BASE_URL, TIMEOUT

def generate_random_string(length):
    """Генерирует случайную строку из букв нижнего регистра"""
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def register_new_courier_and_return_login_password():
    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post(f'{BASE_URL}/courier', data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    # возвращаем список
    return login_pass

# Удаляет курьера по логину и паролю
def delete_courier_by_login(login, password):
    
    auth_response = requests.post(
        f'{BASE_URL}/courier/login',
        json={"login": login, "password": password},
        timeout=TIMEOUT
    )
    
    if auth_response.status_code == 200:
        courier_id = auth_response.json().get("id")
        if courier_id:
            delete_response = requests.delete(
                f'{BASE_URL}/courier/{courier_id}',
                timeout=TIMEOUT
            )
            return delete_response.status_code == 200
    return False

# Отменяет заказ по track номеру
def cancel_order(track):
    
    if track:
        response = requests.put(
            f'{BASE_URL}/orders/cancel',
            json={"track": track},
            timeout=TIMEOUT
        )
        return response.status_code == 200
    return False

# Создаёт заказ с указанными цветами и возвращает response
def create_order(color=None):
   
    payload = {
        "firstName": "Тест",
        "lastName": "Тестов",
        "address": "Москва, ул. Тестовая, д.1",
        "metroStation": 4,
        "phone": "+79001234567",
        "rentTime": 5,
        "deliveryDate": "2024-12-31",
        "comment": "Тестовый заказ"
    }
    
    if color is not None:
        payload["color"] = color
    
    response = requests.post(
        f'{BASE_URL}/orders',
        json=payload,
        timeout=TIMEOUT
    )
    
    return response