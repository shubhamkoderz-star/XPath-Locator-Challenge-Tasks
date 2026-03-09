from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:

    # Task 1 - Open Browser and Login using XPath
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://opensource-demo.orangehrmlive.com")

    # Enter Username (XPath Attribute)
    page.fill("xpath=//input[@name='username']", "Admin")

    # Enter Password (XPath Attribute)
    page.fill("xpath=//input[@name='password']", "admin123")

    # Click Login Button
    page.click("xpath=//button[@type='submit']")

    time.sleep(3)

    # Task 2 - XPath using text()
    page.click("xpath=//span[text()='Admin']")

    time.sleep(2)

    # Task 3 - XPath using contains()
    page.fill("xpath=//input[contains(@class,'oxd-input')]", "Admin")

    time.sleep(2)

    # Task 4 - XPath using starts-with()
    page.click("xpath=//button[starts-with(@class,'oxd')]")

    time.sleep(2)

    # Task 5 - Parent Child Relationship
    page.click("xpath=//ul/li/a/span")

    time.sleep(2)

    # Task 6 - Following XPath
    page.click("xpath=//span[text()='Admin']/following::span[1]")

    time.sleep(2)

    # Task 7 - Preceding XPath
    page.click("xpath=//span[text()='PIM']/preceding::span[1]")

    time.sleep(2)

    # Task 8 - XPath with Index
    page.click("xpath=(//ul/li)[2]")

    time.sleep(2)

    # Task 9 - Dynamic XPath (User Dropdown)
    page.click("xpath=//p[contains(@class,'userdropdown')]")

    time.sleep(2)

    # Task 10 - Advanced XPath Challenge

    # Go to Admin
    page.click("xpath=//span[text()='Admin']")

    time.sleep(2)

    # Click Add User
    page.click("xpath=//button[contains(.,'Add')]")

    time.sleep(3)

    # Employee Name
    page.fill("xpath=(//input[contains(@class,'oxd-input')])[2]", "Admin")

    # Username
    page.fill("xpath=(//input[contains(@class,'oxd-input')])[3]", "TestUser123")

    # Password
    page.fill("xpath=(//input[@type='password'])[1]", "Test@123")

    # Confirm Password
    page.fill("xpath=(//input[@type='password'])[2]", "Test@123")

    # Click Save
    page.click("xpath=//button[contains(.,'Save')]")

    time.sleep(5)

    browser.close()