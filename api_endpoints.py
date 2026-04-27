from config import BASE_URL

class ApiEndpoints:
    
    COURIER = f'{BASE_URL}/courier'
    COURIER_LOGIN = f'{BASE_URL}/courier/login'
    ORDERS = f'{BASE_URL}/orders'
    CANCEL_ORDER = f'{BASE_URL}/orders/cancel'