import requests

class TestCookies:
    def test_cookies(self):
        url = "https://playground.learnqa.ru/api/homework_cookie"
        response = requests.get(url)
        cookies = dict(response.cookies)
        print(cookies)
        assert ("HomeWork" in cookies) and (cookies["HomeWork"] == "hw_value"), "There is no {'HomeWork' : 'hw_value'} in cookies"