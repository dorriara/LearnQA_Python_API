import pytest
from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests
import allure

class TestUserRegister(BaseCase):
    exclude_fields = [
        "password",
        "username",
        "firstName",
        "lastName",
        "email"
    ]

    @allure.title("Успешная регистрация пользователя")
    def test_create_user_successfully(self):
        data = self.prepare_registration_data()

        with allure.step("Отправка запроса на регистрацию"):
            response = MyRequests.post("/user", data=data)

        with allure.step("Проверка ответа"):
            Assertions.assert_code_status(response, 200)
            Assertions.assert_json_has_key(response, "id")

    @allure.title("Регистрация с уже существующим email")
    def test_create_user_with_existing_email(self):
        email = 'vinkotov@example.com'
        data = self.prepare_registration_data(email)

        with allure.step("Отправка запроса на регистрацию"):
            response = MyRequests.post("/user", data=data)

        with allure.step("Проверка ответа"):
            Assertions.assert_code_status(response, 400)
            assert response.content.decode("utf-8") == f"Users with email '{email}' already exists", f"Unexpected response content {response.content}"

    @allure.title("Регистрация с невалидным email")
    def test_create_user_with_invalid_email(self):
        email = "learnqaexample.com"
        data = self.prepare_registration_data(email)

        with allure.step("Отправка запроса на регистрацию"):
            response = MyRequests.post("/user", data=data)

        with allure.step("Проверка ответа"):
            Assertions.assert_code_status(response, 400)
            assert response.content.decode("utf-8") == "Invalid email format", f"Unexpected response content {response.content}"

    @allure.title("Регистрация без обязательного поля {field}")
    @pytest.mark.parametrize('field', exclude_fields)
    def test_create_user_without_required_field(self, field):
        data = self.prepare_registration_data()
        data.pop(field)

        with allure.step("Отправка запроса на регистрацию"):
            response = MyRequests.post("/user", data=data)

        with allure.step("Проверка ответа"):
            Assertions.assert_code_status(response, 400)
            assert response.content.decode("utf-8") == f"The following required params are missed: {field}", f"Unexpected response content {response.content}"

    @allure.title("Регистрация с коротким username")
    def test_create_user_with_short_username(self):
        data = self.prepare_registration_data()
        data["username"] = "a"

        with allure.step("Отправка запроса на регистрацию"):
            response = MyRequests.post("/user", data=data)

        with allure.step("Проверка ответа"):
            Assertions.assert_code_status(response, 400)
            assert response.content.decode("utf-8") == "The value of 'username' field is too short", f"Unexpected response content {response.content}"

    @allure.title("Регистрация с длинным username")
    def test_create_user_with_long_username(self):
        data = self.prepare_registration_data()
        data["username"] = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

        with allure.step("Отправка запроса на регистрацию"):
            response = MyRequests.post("/user", data=data)

        with allure.step("Проверка ответа"):
            Assertions.assert_code_status(response, 400)
            assert response.content.decode("utf-8") == "The value of 'username' field is too long", f"Unexpected response content {response.content}"