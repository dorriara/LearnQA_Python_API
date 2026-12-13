import pytest
from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests
import allure

class TestUserAuth(BaseCase):
    exclude_params = [
        ("no_cookies"),
        ("no_token")
    ]

    def setup_method(self):
        auth = self.login('vinkotov@example.com', '1234')
        self.auth_sid = auth['auth_sid']
        self.token = auth['token']
        self.user_id_from_auth_method = auth['user_id']

    @allure.title("Успешная авторизация пользователя")
    def test_auth_user(self):
        with allure.step("Запрос статуса авторизации"):
            response2 = MyRequests.get(
                "/user/auth",
                headers={"x-csrf-token": self.token},
                cookies={"auth_sid": self.auth_sid}
            )

        with allure.step("Проверка, что user_id совпадает"):
            Assertions.assert_json_value_by_name(
                response2,
                "user_id",
                self.user_id_from_auth_method,
                "User id from auth method is not equal to user id from check method"
            )

    @allure.title("Проверка авторизации без cookie или токена: {condition}")
    @pytest.mark.parametrize('condition', exclude_params)
    def test_negative_auth_check(self, condition):
        with allure.step("Запрос статуса авторизации без части ключей"):
            if condition == "no_cookies":
                response2 = MyRequests.get(
                    "/user/auth",
                    headers={"x-csrf-token": self.token}
                )
            else:
                response2 = MyRequests.get(
                    "/user/auth",
                    cookies={"auth_sid": self.auth_sid}
                )

        with allure.step("Проверка, что user_id равен 0"):
            Assertions.assert_json_value_by_name(
                response2,
                "user_id",
                0,
                f"User is authorized with condition {condition}"
            )