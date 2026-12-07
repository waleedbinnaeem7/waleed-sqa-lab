import time
import unittest
from datetime import datetime
from selenium import webdriver

class ScreenshotTest(unittest.TestCase):

    def setUp(self):

        self.driver = webdriver.Chrome()

        self.driver.maximize_window()

    def test_page_title(self):

        self.driver.get("https://www.google.com")
        time.sleep(3)

        title = self.driver.title

        print("Website Title:", title)

        self.assertIn("Google", title)

    def tearDown(self):

        result = self._outcome.result

        failed = any(
            test == self
            for test, error in result.failures + result.errors
        )

        if failed:

            timestamp = datetime.now().strftime(
                "%Y-%m-%d_%H-%M-%S"
            )

            filename = "failure_" + timestamp + ".png"

            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

        else:

            print("Test passed. No failure screenshot needed.")

        self.driver.quit()

if __name__ == "__main__":

    unittest.main()