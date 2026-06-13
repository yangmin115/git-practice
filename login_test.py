"""登录接口测试用例"""
import requests

def test_login_success():
    """正常登录"""
    resp = requests.post("https://api.example.com/login", json={
        "username": "admin",
        "password": "123456"
    })
    assert resp.status_code == 200
    assert "token" in resp.json()


def test_login_wrong_password():
    """密码错误"""
    resp = requests.post("https://api.example.com/login", json={
        "username": "admin",
        "password": "wrong"
    })
    assert resp.status_code == 401
