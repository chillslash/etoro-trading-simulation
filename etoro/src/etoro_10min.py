from selenium import webdriver
import time
import undetected_chromedriver as uc
from selenium.webdriver.common.keys import Keys
import datetime

opts = webdriver.ChromeOptions()
opts.add_argument('--start-maximized')

email = ""
password = ""
link = "https://www.etoro.com/login"
stock_name = "EURUSD"
stock_position = '5'

# Minus 1 minute from the output
def r_brac(s):
    copy = True
    new_s = ""
    for i in s:
        if i == '<':
            copy = False

        if copy:
            new_s += i

        if i == '>':
            copy = True

    return float(new_s)


class Bot:
    def __init__(self):

        print("Loading...")

        self.driver = uc.Chrome(options=opts)

        self.bal = 0 # balance
        self.grad = True  # gradient
        self.updip = False
        self.bull = False  # holding shares
        self.slast = 0  # last sell price
        self.blast = 0 # last buy price
        self.dip = 0  # last dip
        self.peak = 0  # last peak

        self.login(link)

        self.split()

        self.watch()

    def login(self, link):

        self.driver.get(link)

        email_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[1]/et-login[1]/et-login-sts[1]/div[1]/div[1]/div[1]/form[1]/div[1]/input[1]"
        self.driver.find_element_by_xpath(email_box).send_keys(email)

        time.sleep(1)

        password_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[1]/et-login[1]/et-login-sts[1]/div[1]/div[1]/div[1]/form[1]/div[2]/input[1]"
        self.driver.find_element_by_xpath(password_box).send_keys(password)

        time.sleep(1)

        login_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[1]/et-login[1]/et-login-sts[1]/div[1]/div[1]/div[1]/form[1]/button[1]"
        self.driver.find_element_by_xpath(login_box).click()

        time.sleep(4)

        self.start()

    def start(self):

        drop_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[1]/et-layout-menu/div[1]/div[2]/div[1]/div[2]/et-select[1]/div[1]/et-select-header[1]"
        self.driver.find_element_by_xpath(drop_box).click()

        time.sleep(0.5)

        virt_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[1]/et-layout-menu/div[1]/div[2]/div[1]/div[2]/et-select[1]/div[2]/div[1]/div[2]/et-select-body[1]/et-select-body-option[2]"
        self.driver.find_element_by_xpath(virt_box).click()

        time.sleep(0.5)

        self.driver.find_element_by_class_name('toggle-account-button').click()

        time.sleep(2)

        bal_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/footer[1]/et-account-balance[1]/div[1]/div[1]/span[1]"
        self.bal = float(self.driver.find_element_by_xpath(bal_box).get_attribute('innerHTML').replace('$', '').replace(',', ''))


    def split(self):

        # Tab 1 (Trade)
        search_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/header[1]/et-layout-header[1]/div[1]/div[1]/et-header-search/div[1]/et-autocomplete[1]/div[1]/div[1]/input[1]"
        self.driver.find_element_by_xpath(search_box).send_keys(stock_name)
        time.sleep(1)
        self.driver.find_element_by_xpath(search_box).send_keys(Keys.ENTER)
        time.sleep(2)


        # Tab 2 (Sell)
        self.driver.execute_script("window.open('','_blank')")
        self.driver.switch_to.window(self.driver.window_handles[1])
        self.driver.get("https://etoro.com/portfolio")
        time.sleep(2)


        # Tab 3 (Price Change)
        self.driver.execute_script("window.open('','_blank')")
        self.driver.switch_to.window(self.driver.window_handles[2])
        self.driver.get("https://etoro.com")


    def watch(self):

        time.sleep(1)
        print("Loading Completed!")

        while True:

            # 1s sleep if not bull

            if str(datetime.datetime.now())[15:19] < '9:45' and str(datetime.datetime.now())[15:19] != '0:00' and not self.bull:
                time.sleep(10)

            # Every min checking

            elif str(datetime.datetime.now())[15:19] == '0:00':

                sell_box = f"/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/et-watchlist[1]/div[2]/div[1]/et-watchlist-list[1]/section[1]/section[1]/section[{stock_position}]/et-instrument-row[1]/et-instrument-trading-row[1]/div[1]/et-buy-sell-buttons[1]/et-buy-sell-button[1]/div[1]/div[2]"
                sprice = r_brac(self.driver.find_element_by_xpath(sell_box).get_attribute('innerHTML'))

                buy_box = f"/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/et-watchlist[1]/div[2]/div[1]/et-watchlist-list[1]/section[1]/section[1]/section[{stock_position}]/et-instrument-row[1]/et-instrument-trading-row[1]/div[1]/et-buy-sell-buttons[1]/et-buy-sell-button[2]/div[1]/div[2]"
                bprice = r_brac(self.driver.find_element_by_xpath(buy_box).get_attribute('innerHTML'))

                if sprice != self.slast:  # or bprice != self.blast:

                    self.algo(sprice, bprice)

                if not self.bull:

                    time.sleep(500)

                else:
                    time.sleep(1)

            # Every second checking if bull

            elif str(datetime.datetime.now())[15:19] < '9:45' and str(datetime.datetime.now())[15:19] != '0:00' and self.bull:

                sell_box = f"/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/et-watchlist[1]/div[2]/div[1]/et-watchlist-list[1]/section[1]/section[1]/section[{stock_position}]/et-instrument-row[1]/et-instrument-trading-row[1]/div[1]/et-buy-sell-buttons[1]/et-buy-sell-button[1]/div[1]/div[2]"
                sprice = r_brac(self.driver.find_element_by_xpath(sell_box).get_attribute('innerHTML'))

                buy_box = f"/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/et-watchlist[1]/div[2]/div[1]/et-watchlist-list[1]/section[1]/section[1]/section[{stock_position}]/et-instrument-row[1]/et-instrument-trading-row[1]/div[1]/et-buy-sell-buttons[1]/et-buy-sell-button[2]/div[1]/div[2]"
                bprice = r_brac(self.driver.find_element_by_xpath(buy_box).get_attribute('innerHTML'))

                if sprice < self.dip:  # If price hits lower than support line (dip), sell
                    self.sell()
                    self.bull = False
                    self.updip = False

                if str(datetime.datetime.now())[17:19] < '58' and str(datetime.datetime.now())[17:19] != '00':
                    time.sleep(1)


    def buy(self):

        print('Buying!')

        self.driver.switch_to.window(self.driver.window_handles[0])

        try:
            trade_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/et-market[1]/div[1]/div[1]/et-market-header[1]/div[1]/div[2]/trade-button[1]/div[1]"
            self.driver.find_element_by_xpath(trade_box).click()

        except:

            time.sleep(5)

            search_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/header[1]/et-layout-header[1]/div[1]/div[1]/et-header-search/div[1]/et-autocomplete[1]/div[1]/div[1]/input[1]"
            self.driver.find_element_by_xpath(search_box).send_keys('eurusd')
            time.sleep(1)
            self.driver.find_element_by_xpath(search_box).send_keys(Keys.ENTER)
            time.sleep(1)

            trade_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/et-market[1]/div[1]/div[1]/et-market-header[1]/div[1]/div[2]/trade-button[1]/div[1]"
            self.driver.find_element_by_xpath(trade_box).click()

        time.sleep(2)

        self.driver.find_element_by_class_name('execution-button.button-standard.button-blue.pointer.ng-scope').click()

        time.sleep(1)

        self.driver.switch_to.window(self.driver.window_handles[1])
        self.driver.get("https://etoro.com/portfolio")

        self.driver.switch_to.window(self.driver.window_handles[2])

        bal_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/footer[1]/et-account-balance[1]/div[1]/div[1]/span[1]"
        self.bal = float(self.driver.find_element_by_xpath(bal_box).get_attribute('innerHTML').replace('$', '').replace(',', ''))


    def sell(self):

        print('Selling!')

        self.driver.switch_to.window(self.driver.window_handles[1])
        time.sleep(2)

        index = None

        try:
            sell_page_name_box = f"/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/div[1]/div[2]/portfolio-list-view[1]/div[1]/ui-table[1]/ui-table-body[1]/div[{i}]/a[1]/div[1]/div[2]/div[1]"
            self.driver.find_element_by_xpath(sell_page_name_box).get_attribute('innerHTML')
        except:
            time.sleep(5)


        for i in range(1, 3):
            sell_page_name_box = f"/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/div[1]/div[2]/portfolio-list-view[1]/div[1]/ui-table[1]/ui-table-body[1]/div[{i}]/a[1]/div[1]/div[2]/div[1]"
            if self.driver.find_element_by_xpath(sell_page_name_box).get_attribute('innerHTML').strip() == stock_name:
                index = i
                break

        sell_page_box = f"/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/div[1]/div[2]/portfolio-list-view[1]/div[1]/ui-table[1]/ui-table-body[1]/div[{index}]/a[1]"
        self.driver.find_element_by_xpath(sell_page_box).click()
        time.sleep(1)

        cancel_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/div[2]/div[1]/div[2]/span[1]/ui-table[1]/ui-table-body[1]/div[1]/div[3]/ui-table-button-cell[1]/div[2]"
        self.driver.find_element_by_xpath(cancel_box).click()
        time.sleep(2)

        self.driver.find_element_by_class_name('w-sm-footer-button.e-btn-big.red.pointer').click()

        time.sleep(1)

        self.driver.switch_to.window(self.driver.window_handles[2])

        bal_box = "/html[1]/body[1]/ui-layout[1]/div[1]/div[1]/footer[1]/et-account-balance[1]/div[1]/div[1]/span[1]"
        self.bal = float(self.driver.find_element_by_xpath(bal_box).get_attribute('innerHTML').replace('$', '').replace(',', ''))

    def algo(self, sprice, bprice):

        if sprice > self.slast and self.grad == False:  # Increasing after a decrease (change in gradient to positive)

            if self.slast > self.dip and self.dip != 0:  # Dip is higher than the previous dip

                if self.updip == False:  # If there has already been two consecutive increasing dips

                    self.updip = True


            self.dip = self.slast
            self.grad = True


        elif sprice < self.slast and self.grad == True:  # Decreasing after an increase (change in gradient to negative)
            self.peak = self.slast
            self.grad = False

        if sprice > self.peak and self.peak != 0 and self.bull == False and self.updip == True:
            self.buy()
            self.bull = True

        print(sprice, self.slast, self.dip, self.peak, self.grad, self.bull, str(datetime.datetime.now())[11:19], self.bal)

        self.slast = sprice


Bot()
