import time
import undetected_chromedriver as uc
import random

class Selenitoro:
    def __init__(self):
        self.login_URL = "https://www.etoro.com/login"
        self.email = ""
        self.password = ""
        self.instrument = "eurusd"
        self.in_virtual = True

        # initialising chromedriver and opening the etoro login page
        self.main_driver = uc.Chrome()
        self.main_driver.maximize_window()  # For maximizing window
        self.main_driver.implicitly_wait(20)  # gives an implicit wait for 20 seconds
        self.main_driver.get(self.login_URL)
        self.random_sleep()

        self.login(self.main_driver)
        self.navigate_to_trading_page()

    def login(self, driver):
        username_x = "//input[@name='username']"
        password_x = "//input[@name='password']"
        signin_x = "//button[contains(text(),'Sign in')]"

        print("logging in to the etoro website")

        driver.find_element_by_xpath(username_x).send_keys(self.email)
        self.random_sleep()
        driver.find_element_by_xpath(password_x).send_keys(self.password)
        self.random_sleep()
        driver.find_element_by_xpath(signin_x).click()
        self.random_sleep()
        time.sleep(3)
        print("login sucessful")

        # moving to a virtual account if were supposed to
        if self.in_virtual:
            print("moving to virtual")
            drop_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[1]/et-layout-menu/div[1]/div[2]/div[1]/div[2]/et-select[1]/div[1]/et-select-header[1]"
            self.click_btn(drop_box, driver)

            virt_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[1]/et-layout-menu/div[1]/div[2]/div[1]/div[2]/et-select[1]/div[2]/div[1]/div[2]/et-select-body[1]/et-select-body-option[2]"
            self.click_btn(virt_box, driver)
            time.sleep(2.5)

            driver.find_element_by_class_name('toggle-account-button').click()
            time.sleep(3)

    # function to navigate to the page where you place orders (main_driver)
    def navigate_to_trading_page(self):
        print("navigating to the trading page")
        trading_URL = "https://www.etoro.com/markets/eurusd/chart".format(self.instrument.lower())
        self.main_driver.get(trading_URL)
        self.random_sleep()

    # function to place an order (action = 1 for BUY, action = -1 for SELL)
    def place_order(self, action, amount, take_profit, stop_loss):

        # clicking on the trade button if possible
        print("clicking on trade btn")
        trade_x = "/html/body/ui-layout/div/div/div[2]/et-market/div/div/et-market-header/div/div[2]/trade-button"
        self.click_btn(trade_x, self.main_driver)
        time.sleep(0.5)

        if int(action) == 1:
            # clicking on the buy tab if possible
            print("clicking on buy tab")
            buy_x = "//*[@id='open-position-view']/div[1]/div[1]/button[2]"
            self.click_btn(buy_x, self.main_driver)

        elif int(action) == -1:
            # clicking on the buy tab if possible
            print("clicking on sell tab")
            sell_x = "//*[@id='open-position-view']/div[1]/div[1]/button[1]"
            self.click_btn(sell_x, self.main_driver)
        else:
            print("invlaid action parameter (action = 1 for BUY, action = -1 for SELL)")

        # entering the amount
        print("entering position amount")
        time.sleep(2)
        amount_x = " //*[@id='open-position-view']/div[2]/div/div[2]/div[2]/div[1]/div[2]/input"
        self.main_driver.find_element_by_xpath(amount_x).send_keys("\b\b\b\b\b\b\b\b\b\b\b\b\b\b\b")
        self.random_sleep()
        self.main_driver.find_element_by_xpath(amount_x).send_keys(str(amount))
        self.random_sleep()

        # setting the stop loss (NOTE: add safety net later to make sure this was set correctly)
        print("setting stop loss -> {}".format(str(stop_loss)))
        stop_loss_x = "//*[@id='open-position-view']/div[2]/div/div[3]/tabs/div[1]/div[2]/tabstitles/tabtitle[1]/a/span/div[2]"
        self.click_btn(stop_loss_x, self.main_driver)
        self.random_sleep()
        stop_loss_txt_x = "//*[@id='open-position-view']/div[2]/div/div[3]/tabs/div[3]/tabscontent/tab[1]/div/div/div[1]/div[1]/div[2]/input"
        self.input_text(stop_loss_txt_x, str(stop_loss), self.main_driver)

        # setting the take profit (NOTE: add safety net later to make sure this was set correctly)
        print("setting take profit -> {}".format(str(take_profit)))
        take_profit_x = "//*[@id='open-position-view']/div[2]/div/div[3]/tabs/div[1]/div[2]/tabstitles/tabtitle[3]/a/span/div[2]"
        self.click_btn(take_profit_x, self.main_driver)
        self.random_sleep()
        take_profit_txt_x = "//*[@id='open-position-view']/div[2]/div/div[3]/tabs/div[3]/tabscontent/tab[3]/div/div/div/div[1]/div[2]/input"
        self.input_text(take_profit_txt_x, str(take_profit), self.main_driver)

        # clicking somewhere else on the page(to activate the order btn)
        random_click_x = "//*[@id='open-position-view']/div[2]/div/div[2]/div[2]/div[2]/div/div/div[1]"
        self.click_btn(random_click_x, self.main_driver)
        self.random_sleep()

        # executing the order
        print("executing order")
        execute_x = "//*[@id='open-position-view']/div[2]/div/div[4]/div/button"
        self.main_driver.find_element_by_xpath(execute_x).click()
        print("order sent")

    # function to click a button safely with only the xpath
    def click_btn(self, x_path, driver):
        try:
            driver.find_element_by_xpath(x_path).click()
            self.random_sleep()
        except:
            print("failed")

    # function to clear than fill a textfield with text
    def input_text(self, xpth, text, driver):
        driver.find_element_by_xpath(xpth).send_keys("\b\b\b\b\b\b\b")  # to remove previous txt
        self.random_sleep()
        driver.find_element_by_xpath(xpth).send_keys(text)
        self.random_sleep()

    # function to sleep for a short random amount of time
    def random_sleep(self):
        duration = (random.randint(9, 18) / 10)
        time.sleep(duration)

Selenitoro()