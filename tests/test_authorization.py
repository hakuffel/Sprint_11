import allure
from api_methods.user_api import UserApi


class TestAuthorization:

    @allure.title("Успешная авторизация ранее зарегистрированного пользователя")
    def test_success_login(self, registered_user):
        response = UserApi().login(registered_user["email"], registered_user["password"])

        assert response.status_code == 201
        assert "access_token" in response.json()["token"]
