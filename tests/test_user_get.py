from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests
import allure

class TestUserGet(BaseCase):
    @allure.title("Получение данных пользователя без авторизации")
    def test_get_user_details_not_auth(self):
        with allure.step("Запрос данных пользователя без ключей авторизации"):
            response = MyRequests.get("/user/2")

        with allure.step("Проверка, что видны только публичные поля"):
            Assertions.assert_json_has_key(response, "username")
            Assertions.assert_json_has_not_key(response, "email")
            Assertions.assert_json_has_not_key(response, "firstName")
            Assertions.assert_json_has_not_key(response, "lastName")

    @allure.title("Получение собственных данных пользователя")
    def test_get_user_details_auth_as_same_name(self):
        auth = self.login('vinkotov@example.com', '1234')

        with allure.step("Запрос собственных данных"):
            response = MyRequests.get(
                f"/user/{auth['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']}
            )

        with allure.step("Проверка, что видны все поля"):
            expected_fields = ["username", "email", "firstName", "lastName"]
            Assertions.assert_json_has_keys(response, expected_fields)

    @allure.title("Получение данных другого пользователя под авторизацией")
    def test_get_user_details_auth_as_other_user(self):
        auth = self.login('vinkotov@example.com', '1234')

        other_user_id = 1
        while other_user_id == auth['user_id'] or MyRequests.get(f"/user/{other_user_id}").status_code != 200:
            other_user_id += 1

        with allure.step("Запрос данных другого пользователя"):
            response = MyRequests.get(
                f"/user/{other_user_id}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']}
            )

        with allure.step("Проверка, что видны только публичные поля"):
            Assertions.assert_json_has_key(response, "username")
            Assertions.assert_json_has_not_key(response, "email")
            Assertions.assert_json_has_not_key(response, "firstName")
            Assertions.assert_json_has_not_key(response, "lastName")