import allure
from api_methods.ad_api import AdApi
from data import AdData


class TestAdEdit:

    @allure.title("Успешное редактирование поля объявления")
    def test_success_edit_ad(self, created_ad):
        ad_id, token = created_ad
        updated_fields = AdData.edited_ad()

        response = AdApi().edit_ad(token, ad_id, updated_fields)

        assert response.status_code == 200

    @allure.title("Редактирование объявления не тем пользователем, который его создал")
    def test_edit_ad_by_another_user(self, created_ad, second_token):
        ad_id, _owner_token = created_ad
        updated_fields = AdData.edited_ad()

        response = AdApi().edit_ad(second_token, ad_id, updated_fields)

        assert response.status_code == 401
