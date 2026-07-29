import allure
from api_methods.ad_api import AdApi


class TestAdDelete:

    @allure.title("Успешное удаление объявления")
    def test_success_delete_ad(self, created_ad):
        ad_id, token = created_ad

        response = AdApi().delete_ad(token, ad_id)

        assert response.status_code in (200, 204)
