from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, url: str):
        self.page.goto(url)

    def is_element_visible(self, locator: str, timeout: int = 5000) -> bool:
        """
                Универсальная проверка видимости элемента на любой странице.

                Args:
                    locator (str): селектор элемента (CSS, XPath и т.д.)
                    timeout (int): время ожидания в мс (по умолчанию 5 с)


                Returns:
                    bool: True, если элемент виден; False — если не найден или не виден
                """
        try:
            expect(self.page.locator(locator)).to_be_visible(timeout=timeout)
            return True
        except Exception:
            return False

    def assert_element_visible(self, locator: str, message: str = None):
        """Утверждение видимости элемента с кастомным сообщением."""
        if not self.is_element_visible(locator):
            custom_msg = message or f"Элемент '{locator}' не виден на странице"
            raise AssertionError(custom_msg)

    def wait_for_element(self, locator: str, timeout: int = 10000):
        """Ожидание появления элемента с таймаутом."""
        self.page.wait_for_selector(locator, timeout=timeout)

    def element_has_text(self, locator: str, expected_text: str, timeout: int = 5000) -> bool:
        """Проверка наличия текста в элементе."""
        try:
            element = self.page.locator(locator)
            expect(element).to_have_text(expected_text, timeout=timeout)
            return True
        except Exception:
            return False

    def click(self, locator: str):
        self.page.locator(locator).click()

    def fill(self, locator: str, text: str):
        self.page.locator(locator).fill(text)