class Endpoints:
    BASE_URL = 'https://qa-stellarburgers.education-services.ru'

    #Эндпоинты
    #Создание пользователя
    REGISTER ='/api/auth/register'
    #Логин пользователя
    LOGIN = '/api/auth/login'
    #Удаление, получение данных пользователя
    USER = '/api/auth/user'
    #Создание заказа для пользователя/получение заказов конкретного пользователя
    ORDERS_USER = '/api/orders'