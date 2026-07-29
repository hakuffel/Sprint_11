class Endpoints:

    BASE_URL = "https://qa-desk.education-services.ru"
    SIGNUP = "/api/signup"
    SIGNIN = "/api/signin"
    CREATE_LISTING = "/api/create-listing"
    UPDATE_OFFER = "/api/update-offer"
    LISTINGS = "/api/listings"


class UserData:

    @staticmethod
    def generate_user(email, password):
        return {
            "email": email,
            "password": password,
            "submitPassword": password,
        }


class AdData:

    CATEGORIES = ["Транспорт", "Недвижимость", "Электроника"]
    CONDITIONS = ["Новое", "Б/у"]

    @staticmethod
    def new_ad():
        return {
            "name": "Тестовая объява",
            "category": AdData.CATEGORIES[0],
            "condition": AdData.CONDITIONS[0],
            "city": "Москва",
            "description": "Продаю",
            "price": "15000",
        }

    @staticmethod
    def edited_ad():
        return {
            "name": "Тестовая объява снова",
            "category": AdData.CATEGORIES[0],
            "condition": AdData.CONDITIONS[0],
            "city": "Москва",
            "description": "Продаю срочно",
            "price": "12000",
        }

