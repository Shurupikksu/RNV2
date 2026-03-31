import pytest
from pages.login_page import LoginPage


@pytest.mark.parametrize("email,password", [
    ("testqa082@gmail.com", "Testing123"),  # Existing user
    ("testqa000@gmail.com", "Testing123123"),  # User doesn't exists
])
def test_login(page, email, password):
    """
    Test login action on Reverbnation V2(SL):
    1. Go to login page.
    2. Input email/password.
    3. Check results.
    """
    login_page = LoginPage(page)

    # 1. Go to login page
    login_page.navigate_to_login()

    # 2. Login action
    login_page.login(email, password)

    if email == "testqa082@gmail.com" and password == "Testing123":
        # 3. Check successful login
        assert login_page.is_logged_in(), "Login wasn't successful, user is not found"
        print("Login successful!")
    else:
        # 3. Check error message if login wasn't successful
        error_msg = login_page.get_error_message()
        assert error_msg, "No error message"
        print(f"Login error: {error_msg}")
