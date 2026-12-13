from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests
import allure

class TestUserDelete(BaseCase):
    @allure.title("Попытка удалить защищённого пользователя ID 2")
    def test_delete_user_id_2(self):
        auth = self.login('vinkotov@example.com', '1234')

        with allure.step("Отправка запроса на удаление"):
            response = MyRequests.delete(
                f"/user/{auth['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']}
            )

        with allure.step("Проверка статуса ответа"):
            Assertions.assert_code_status(response, 400)

    @allure.title("Удаление только что созданного пользователя")
    def test_delete_just_created_user(self):
        user = self.create_user()
        auth = self.login(user['email'], user['password'])

        with allure.step("Отправка запроса на удаление"):
            response = MyRequests.delete(
                f"/user/{user['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']}
            )
            Assertions.assert_code_status(response, 200)

        with allure.step("Проверка, что пользователь удалён"):
            response2 = MyRequests.get(
                f"/user/{user['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']}
            )
            Assertions.assert_code_status(response2, 404)

    @allure.title("Удаление пользователя под ключами другого пользователя")
    def test_delete_user_auth_as_other_user(self):
        user_a = self.create_user()
        auth = self.login(user_a['email'], user_a['password'])
        user_b = self.create_user()

        with allure.step("Отправка запроса на удаление пользователя Б под ключами пользователя А"):
            response = MyRequests.delete(
                f"/user/{user_b['user_id']}",
                headers={"x-csrf-token": auth['token']},
                cookies={"auth_sid": auth['auth_sid']}
            )

        with allure.step("Проверка статуса ответа"):
            Assertions.assert_code_status(response, 400)