import allure
from requests_toolbelt import MultipartEncoder
from api_methods.base_api import BaseApi
from data import Endpoints
from helpers import DataGenerator


class AdApi(BaseApi):

    @allure.step("Создать объявление")
    def create_ad(self, token, ad_data):
        headers = self.auth_header(token)
        files = {"images": ("image.gif", DataGenerator.test_image_bytes(), "image/gif")}
        response = self.post(Endpoints.CREATE_LISTING, data=ad_data, files=files, headers=headers)
        return response

    @allure.step("Отредактировать объявление")
    def edit_ad(self, token, ad_id, updated_fields):
        encoder = MultipartEncoder(fields=updated_fields)
        headers = self.auth_header(token)
        headers["Content-Type"] = encoder.content_type
        response = self.patch(f"{Endpoints.UPDATE_OFFER}/{ad_id}", data=encoder, headers=headers)
        return response

    @allure.step("Удалить объявление")
    def delete_ad(self, token, ad_id):
        headers = self.auth_header(token)
        response = self.delete(f"{Endpoints.LISTINGS}/{ad_id}", headers=headers)
        return response
