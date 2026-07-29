import allure
from api_methods.user_api import UserApi
from data import UserData
from helpers import DataGenerator


class TestRegistration:

    @allure.title("Успешная регистрация нового пользователя с уникальным email")
    def test_success_registration(self):
        email = DataGenerator.gen_email()
        password = DataGenerator.gen_password()
        user_data = UserData.generate_user(email, password)

        response = UserApi().register(user_data)

        assert response.status_code == 201

    @allure.title("Повторная регистрация пользователя с уже существующим email")
    def test_registration_with_existing_email(self, registered_user):
        duplicate_user_data = UserData.generate_user(registered_user["email"], DataGenerator.gen_password())

        response = UserApi().register(duplicate_user_data)

        assert response.status_code == 400
