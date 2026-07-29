import requests
from data import Endpoints


class BaseApi:

    def __init__(self):
        self.base_url = Endpoints.BASE_URL

    def post(self, path, json=None, data=None, files=None, headers=None):
        return requests.post(
            self.base_url + path, json=json, data=data, files=files, headers=headers, verify=False
        )

    def patch(self, path, data=None, headers=None):
        return requests.patch(self.base_url + path, data=data, headers=headers, verify=False)

    def delete(self, path, headers=None):
        return requests.delete(self.base_url + path, headers=headers, verify=False)

    @staticmethod
    def auth_header(token):
        return {"Authorization": f"Bearer {token}"}
