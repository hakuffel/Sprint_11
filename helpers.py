import base64
import random
import string
from faker import Faker


class DataGenerator:

    fake = Faker()

    TEST_IMAGE_BASE64 = "R0lGODlhAQABAIAAAAAAAP///ycAAAAAAQABAAACAUwAOw=="

    @staticmethod
    def email_fake():
        return DataGenerator.fake.email()

    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        return "".join(random.choice(letters) for _ in range(length))

    @staticmethod
    def gen_email():
        return DataGenerator.email_fake()

    @staticmethod
    def gen_password():
        return DataGenerator.generate_random_string(10)

    @staticmethod
    def test_image_bytes():
        return base64.b64decode(DataGenerator.TEST_IMAGE_BASE64)
