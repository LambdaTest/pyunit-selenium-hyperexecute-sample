import os
import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import HtmlTestRunner

# Username and AccessKey available at https://accounts.lambdatest.com/detail/profile
username = os.environ.get("LT_USERNAME")
access_key = os.environ.get("LT_ACCESS_KEY")

# Get the Present Working Directory since that is the place where the report
# would be stored
current_directory = os.getcwd()

# Optional pause (in seconds) between steps, e.g. STEP_DELAY=2 to make the video easier to follow
STEP_DELAY = float(os.environ.get("STEP_DELAY", 0))

class HyperTestPyUnitTest(unittest.TestCase):
    # Generate capabilites from here: https://www.lambdatest.com/capabilities-generator/
    # setUp runs before each test case and
    def setUp(self):
        options = webdriver.FirefoxOptions()
        options.browser_version = 'latest'
        options.platform_name = os.environ.get("TARGET_OS")
        
        # LambdaTest specific capabilities
        lt_options = {
            "build": '[Python] [Test Scenario-1] HyperTest demo using PyUnit framework',
            "name": '[Python] [Test Scenario-1] HyperTest demo using PyUnit framework',
        }
        options.set_capability('LT:Options', lt_options)
        
        self.driver = webdriver.Remote(
           command_executor="https://{}:{}@hub.lambdatest.com/wd/hub".format(username, access_key),
           options=options)


# tearDown runs after each test case
    def tearDown(self):
        self.driver.quit()

    def test_unit_user_should_able_to_add_item(self):
        driver = self.driver

        wait = WebDriverWait(driver, 20)
        item_text = "Yey, Let's add it to list"

        # Url
        driver.get("https://www.testmuai.com/selenium-playground/todo-app/")

        # Click on the first two check boxes and verify they are selected.
        # The page is server-rendered, so it is visible before it reacts to clicks.
        # The counter only changes once the app is ready, so click until it does.
        def check_item(name, expected_count):
            def counted(d):
                counter = d.find_element(By.XPATH, "//p[contains(., 'tasks remaining')]")
                return expected_count in counter.text

            def click_until_counted(d):
                if not counted(d):
                    d.find_element(By.NAME, name).click()
                return counted(d)

            wait.until(click_until_counted, "To-do app did not become interactive")
            wait.until(EC.element_located_to_be_selected((By.NAME, name)))
            time.sleep(STEP_DELAY)

        check_item("li1", "4 of 5")
        check_item("li2", "3 of 5")

        # Enter item in textfield
        textfield = wait.until(EC.element_to_be_clickable((By.ID, "sampletodotext")))
        textfield.send_keys(item_text)
        time.sleep(STEP_DELAY)

        # Click on add button
        wait.until(EC.element_to_be_clickable((By.ID, "addbutton"))).click()
        time.sleep(STEP_DELAY)

        # Verify the added item
        added_item = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//li//span[contains(text(),\"{}\")]".format(item_text)))).text
        self.assertEqual(added_item, item_text)
        print(added_item)

if __name__ == '__main__':
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output='example_1'))
