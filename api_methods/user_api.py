import allure
from api_methods.base_api import BaseApi
from data import Endpoints


class UserApi(BaseApi):

    @allure.step("Зарегистрировать пользователя")
    def register(self, user_data):
        response = self.post(Endpoints.SIGNUP, json=user_data)
        return response

    @allure.step("Авторизовать пользователя")
    def login(self, email, password):
        payload = {"email": email, "password": password}
        response = self.post(Endpoints.SIGNIN, json=payload)
        return response
