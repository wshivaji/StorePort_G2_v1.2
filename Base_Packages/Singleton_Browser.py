from playwright.sync_api import sync_playwright


class SingletonBrowser:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.playwright = sync_playwright().start()
            cls._instance.browser = cls._instance.playwright.chromium.launch(
                headless=False, slow_mo=300
            )
            cls._instance.context = cls._instance.browser.new_context()
            cls._instance.page = cls._instance.context.new_page()
        # if cls._instance is None:
        #     cls._instance = super(SingletonBrowser, cls).__new__(cls)
        #     cls._instance.playwright = sync_playwright().start()
        #     cls._instance.browser = cls._instance.playwright.chromium.launch(headless=False)
        #     cls._instance.context = cls._instance.browser.new_context()
        #     cls._instance.page = cls._instance.context.new_page()
        return cls._instance

    def get_page(self):
        return self.page

    def close(self):
        self.context.close()
        self.browser.close()
        self.playwright.stop()
        SingletonBrowser._instance = None
