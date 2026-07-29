import pytest
from api_methods.user_api import UserApi
from api_methods.ad_api import AdApi
from data import UserData, AdData
from helpers import DataGenerator


@pytest.fixture
def registered_user():
    email = DataGenerator.gen_email()
    password = DataGenerator.gen_password()
    user_data = UserData.generate_user(email, password)
    UserApi().register(user_data)
    return user_data


@pytest.fixture
def auth_token(registered_user):
    response = UserApi().login(registered_user["email"], registered_user["password"])
    return response.json()["token"]["access_token"]


@pytest.fixture
def second_token():
    email = DataGenerator.gen_email()
    password = DataGenerator.gen_password()
    user_data = UserData.generate_user(email, password)
    UserApi().register(user_data)
    response = UserApi().login(user_data["email"], user_data["password"])
    return response.json()["token"]["access_token"]


@pytest.fixture
def created_ad(auth_token):
    ad_data = AdData.new_ad()
    response = AdApi().create_ad(auth_token, ad_data)
    ad_id = response.json()["id"]
    return ad_id, auth_token
