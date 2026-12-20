CREATE_COURIER_DATA_WITHOUT_LOGIN = {
    "password": "testpassword123",
    "firstName": "Test"
}

CREATE_COURIER_DATA_WITHOUT_PASSWORD = {
    "login": "courier12345",
    "firstName": "Test"
}

CREATE_COURIER_DATA_WITH_EMPTY_LOGIN = {
    "login": "",
    "password": "testpassword123",
    "firstName": "Test"
}

CREATE_COURIER_DATA_WITH_EMPTY_PASSWORD = {
    "login": "courier12345",
    "password": "",
    "firstName": "Test"
}

LOGIN_COURIER_DATA_WITH_WRONG_LOGIN = {
    "login": "courier123456",
    "password": "testpassword123"
}

LOGIN_COURIER_DATA_WITHOUT_LOGIN = {
    "password": "testpassword123"
}

LOGIN_COURIER_DATA_WITHOUT_PASSWORD = {
    "login": "courier123456"
}

BASE_ORDER_DATA = {
    "firstName": "Петрова",
    "lastName": "Анна",
    "address": "Москва, ул Правды, д. 1",
    "metroStation": 29,
    "phone": "+7 999 999 99 99",
    "rentTime": 3,
    "deliveryDate": "2026-12-26",
    "comment": "Код от домофона 1234"
}

ORDER_DATA_WITH_BLACK = {
    **BASE_ORDER_DATA,
    "color": ["BLACK"]
}

ORDER_DATA_WITH_GREY = {
    **BASE_ORDER_DATA,
    "color": ["GREY"]
}

ORDER_DATA_WITH_TWO_COLORS = {
    **BASE_ORDER_DATA,
    "color": ["BLACK", "GREY"]
}

ORDER_DATA_WITHOUT_COLOR = BASE_ORDER_DATA.copy()
