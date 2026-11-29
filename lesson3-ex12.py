import pytest
import requests

class TestHeaders:
    expected_headers = [
        ("Content-Type", "application/json"),
        ("Content-Length", "15"),
        ("Connection", "keep-alive"),
        ("Keep-Alive", "timeout=10"),
        ("Server", "Apache"),
        ("x-secret-homework-header", "Some secret value"),
        ("Cache-Control", "max-age=0"),
        ("Date", None),
        ("Expires", None)
    ]

    @pytest.mark.parametrize('key, value', expected_headers)
    def test_headers(self, key, value):
        url = "https://playground.learnqa.ru/api/homework_header"
        response = requests.get(url)
        headers = dict(response.headers)
        # print(headers)

        if value is None:
            assert key in headers, f"There is no '{key}' in headers"
        else:
            assert key in headers and headers[key] == value, f"There is no '{key}': '{value}' in headers"