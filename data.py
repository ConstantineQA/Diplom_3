import random
import string

class Data:

    VALID_INGREDIENTS = ["691577430cc94f001a65b859", "691577430cc94f001a65b862"]

    @staticmethod
    def generate_random_string(length=10):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    @staticmethod
    def generate_random_email():
        random_string = Data.generate_random_string()
        return f"{random_string}@test.ru"
