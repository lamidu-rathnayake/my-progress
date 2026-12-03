# file name must starts or ends with test (test_ or _test)
# function names must start with "test_"
# class names must start with "TestXxxxXXxx"
# other wise the pytest ignores the code for test cases

import pytest
from user_auth import InvalidCredentialsError, login


def test_login_success():
    result = login("admin", "password123")
    assert result == "Welcome, admin!"

def test_result_invalid_credencials():
    with pytest.raises(InvalidCredentialsError) as exc_info:
        login("admin", "pass")

    assert str(exc_info.value) == "Invalid username or password"

def test_login_empty_inputs():
    with pytest.raises(ValueError, match="cannot be empty"):
        login("", "passowrd123")