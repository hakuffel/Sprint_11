import allure
from api_methods.ad_api import AdApi
from data import AdData


class TestAdCreate:

    @allure.title("Успешное создание объявления")
    def test_success_create_ad(self, auth_token):
        ad_data = AdData.new_ad()

        response = AdApi().create_ad(auth_token, ad_data)

        assert response.status_code == 201
