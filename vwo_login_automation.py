from playwright.sync_api import sync_playwright, TimeoutError

LOGIN_URL = "https://app.vwo.com/"
EMAIL_SELECTOR = "#login-username"
PASSWORD_SELECTOR = "#login-password"
SIGNIN_BUTTON_SELECTOR = "#js-login-btn"
TOGGLE_PASSWORD_SELECTOR = "button[aria-label='Toggle password visibility']"
INVALID_MESSAGE_TEXT = "Your email, password, IP address or location did not match"


def open_login_page(page):
    page.goto(LOGIN_URL, timeout=30000)
    page.wait_for_selector(EMAIL_SELECTOR, timeout=15000)


def verify_page_loaded(page):
    print("Verifying login page elements...")
    assert page.is_visible(EMAIL_SELECTOR), "Login email field did not appear"
    assert page.is_visible(PASSWORD_SELECTOR), "Login password field did not appear"
    assert page.is_visible(SIGNIN_BUTTON_SELECTOR), "Sign in button did not appear"
    assert page.is_visible("button:has-text('Forgot Password?')"), "Forgot Password link did not appear"
    print("Login page elements verified.")


def validate_invalid_login(page):
    print("Running invalid credentials login attempt...")
    page.fill(EMAIL_SELECTOR, "vinodhmd")
    page.fill(PASSWORD_SELECTOR, "password")
    page.click(SIGNIN_BUTTON_SELECTOR)
    try:
        page.wait_for_selector(f"text={INVALID_MESSAGE_TEXT}", timeout=10000)
    except TimeoutError:
        raise AssertionError("Invalid login error message did not appear")
    print("Invalid login message verified.")


def verify_password_toggle(page):
    print("Verifying password visibility toggle...")
    page.fill(PASSWORD_SELECTOR, "password")
    page.wait_for_selector(TOGGLE_PASSWORD_SELECTOR, timeout=5000)
    assert page.get_attribute(PASSWORD_SELECTOR, "type") == "password"
    page.click(TOGGLE_PASSWORD_SELECTOR)
    assert page.get_attribute(PASSWORD_SELECTOR, "type") == "text"
    page.click(TOGGLE_PASSWORD_SELECTOR)
    assert page.get_attribute(PASSWORD_SELECTOR, "type") == "password"
    print("Password toggle verified.")


def verify_alternate_signin_options(page):
    print("Verifying alternate sign-in options...")
    assert page.is_visible("button:has-text('Sign in with Google')"), "Google sign-in button missing"
    assert page.is_visible("button:has-text('Sign in using SSO')"), "SSO sign-in button missing"
    assert page.is_visible("button:has-text('Sign in with Passkey')"), "Passkey sign-in button missing"
    print("Alternate sign-in options verified.")


def run_all():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        open_login_page(page)
        verify_page_loaded(page)
        verify_alternate_signin_options(page)
        verify_password_toggle(page)
        validate_invalid_login(page)
        browser.close()


if __name__ == "__main__":
    try:
        run_all()
        print("\nAll VWO Python Playwright checks completed successfully.")
    except AssertionError as assertion_error:
        print(f"\nAssertion failed: {assertion_error}")
        raise
    except Exception as exc:
        print(f"\nUnexpected error: {exc}")
        raise
