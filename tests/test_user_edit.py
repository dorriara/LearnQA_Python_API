from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests
import allure

class TestUserEdit(BaseCase):
    @allure.title("Редактирование только что созданного пользователя")
    def test_edit_just_created_user(self):
        user = self.create_user()
        auth = self.login(user['email'], user['password'])

        new_name = "Changed Name"

        with allure.step("Отправка запроса на редактирование"):
            response = MyRequests.put(
                f"/user/{user['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']},
                data={"firstName": new_name}
            )

        with allure.step("Проверка статуса ответа"):
            Assertions.assert_code_status(response, 200)

        with allure.step("Проверка изменённых данных"):
            response2 = MyRequests.get(
                f"/user/{user['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']}
            )
            Assertions.assert_json_value_by_name(
                response2,
                "firstName",
                new_name,
                "Wrong name of the user after edit"
            )

    @allure.title("Редактирование без авторизации")
    def test_edit_user_not_auth(self):
        user = self.create_user()

        with allure.step("Отправка запроса на редактирование без ключей авторизации"):
            response = MyRequests.put(
                f"/user/{user['user_id']}",
                data={"firstName": "Changed Name"}
            )

        with allure.step("Проверка статуса ответа"):
            Assertions.assert_code_status(response, 400)

    @allure.title("Редактирование данных другого пользователя")
    def test_edit_user_auth_as_other_user(self):
        user_a = self.create_user()
        auth = self.login(user_a['email'], user_a['password'])
        user_b = self.create_user()

        with allure.step("Отправка запроса на редактирование пользователя Б под ключами пользователя А"):
            response = MyRequests.put(
                f"/user/{user_b['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']},
                data={"firstName": "Changed Name"}
            )

        with allure.step("Проверка статуса ответа"):
            Assertions.assert_code_status(response, 400)

    @allure.title("Изменение email на невалидный")
    def test_edit_user_email_invalid(self):
        user = self.create_user()
        auth = self.login(user['email'], user['password'])

        with allure.step("Отправка запроса на изменение email"):
            response = MyRequests.put(
                f"/user/{user['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']},
                data={"email": "learnqaexample.com"}
            )

        with allure.step("Проверка статуса ответа"):
            Assertions.assert_code_status(response, 400)

    @allure.title("Изменение firstName на слишком короткое значение")
    def test_edit_user_first_name_short(self):
        user = self.create_user()
        auth = self.login(user['email'], user['password'])

        with allure.step("Отправка запроса на изменение firstName"):
            response = MyRequests.put(
                f"/user/{user['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']},
                data={"firstName": "a"}
            )

        with allure.step("Проверка статуса ответа"):
            Assertions.assert_code_status(response, 400)