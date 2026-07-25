#-------Automate Testing and interaction with an Android application using Appium------------
import os                                               #Interact with OS
from _ast import Assert                                 #Used for working with abstract syntax trees (AST) in python 
from appium import WebDriver                            #Imports Webdriver from appium library to interact with Appium server
from appium.options.common import AppiumOptions         #To configure desired capabilities of the Appium Session
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'io.appium.android.apis',
    'appActivity':'.ApiDemos',
    'app':os.path.abspath(r'c:/xyz.apk')
}       
options = AppiumOptions().load_capabilities(desired_caps)          #initializes AppiumOptions object to config Appium Driver
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)  #Create remote WebDriver instance to connect to the server
driver.remove_app('io.appium.android.apis')                         #Remove apps from device
driver.install_app(driver.capabilities['app'])                      #Installed the app specified in desired capabilities
Assert.assertEquals(driver.is_app_installed('io.appium.android.apis'),True) 
print('App installed Successfully')
driver.open_notifications()                                         #Open the notification panel


#----------------Locators------------ 
import time
from appium import WebDriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.by import By
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'io.appium.android.apis',
    'appActivity':'.ApiDemos'
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)

def capture(driver):
    filename = f"LoginSuccess{int(time.time())}.png"
    driver.save_screenshot(filename)
    return filename
    pass
try:
    driver.find_element(By.ID,"android::id/text1").click()
    time.sleep(2)
    driver.back()
    time.sleep(2)
    driver.find_element(By.ACCESSIBILITY_ID,"App").click()
    capture(driver)
    time.sleep(2)
    driver.back()
    time.sleep(2)
    elements = driver.find_elements(By.CLASS_NAME,"android.widget.TextView")
    for i in range(1, len(elements)):
        print("Value of element is:", elements[i].text)
        time.sleep(2)
        driver.back()
        time.sleep(2)
        if elements[i].text == "Views":
            break
    time.sleep(6)
    driver.quit()
except Exception as e:
    print("Error occurred:", e)


#----------------New Contact------------ 
import time
from appium import WebDriver
from appium.options.common import AppiumOptions
from appium.options.common.touch_action import TouchAction
from selenium.webdriver.common.by import By
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'com.google.android.contacts',
    'appActivity':'com.android.contacts.activities.PeopleActivity'
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
#Find and click contact button
create_contact_button = driver.find_element(By.XPATH,"//android.widget.ImageButton[@content-desc=\"Create contact\"]")
create_contact_button.click()
time.sleep(2)
first_name_field = driver.find_element(By.XPATH,"//android.widget.EditText[@text='First name']")
first_name_field.send_keys("ABC")
last_name_field = driver.find_element(By.XPATH,"//android.widget.EditText[@text='Last name']")
last_name_field.send_keys("ABC")
save_button = driver.find_element(By.XPATH,"//android.widget.Button[@text='Save']")
save_button.click()
driver.press_keycode(4)         #Press the Back key
touch_action = TouchAction(driver)      #Click the APP_Switch key
touch_action.press(x=540, y=1600).release().perform()   #Adjust  coordinates as needed
driver.quit()


#----------------Send Background------------ 
import time
from appium import WebDriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.by import By
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'com.google.android.contacts',
    'appActivity':'com.android.contacts.activities.PeopleActivity'
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
#Find and click contact button
create_contact_button = driver.find_element(By.XPATH,"//android.widget.ImageButton[@content-desc=\"Create contact\"]")
create_contact_button.click()
time.sleep(2)
first_name_field = driver.find_element(By.XPATH,"//android.widget.EditText[@text='First name']")
first_name_field.send_keys("ABC")
driver.hide_keyboard(4)         #Hide keyboard
driver.background_app(10)         #Run app in background
driver.press_keyboard(4)         #Home key code 
time.sleep(3)
driver.quit()

#----------------Dial phone calls------------ 
import time
from appium import WebDriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.by import By
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'com.google.android.dialer',
    'appActivity':'.extensions.GoogleDialtactsActivity'
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
keypad_button = driver.find_element(By.XPATH,"//android.widget.ImageButton[@content-desc=\"key pad\"]") #click keypad
keypad_button.click()
driver.find_element(By.XPATH,"//android.widget.FrameLayout[@content-desc=\"1\"]")       # Click number
driver.find_element(By.XPATH,"//android.widget.FrameLayout[@content-desc=\"2\"]")
dial_button = driver.find_element(By.XPATH,"//android.widget.Button[@content-desc=\"dial\"]") #click keypad
dial_button.click()
driver.background_app(5)         #Run app in background
time.sleep(5)
driver.quit()

#----------------Scroll and Click------------ 
import time
from appium import WebDriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.appiumby import AppiumBy
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'io.appium.android.apis',
    'appActivity':'.ApiDemos'
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
#Find element with text "Views"
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Views")').click() 
#Scroll and find element with the text "Tabs"
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiScrollable(new UiSelector().scrollable(true).instance(0)).scrollIntoView(new UiSelector().text("Tabs").instance(0))').click()

#----------------Tap and LongPress------------ 
import time
from appium import WebDriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.by import By
from appium.options.common.touch_action import TouchAction
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'com.google.android.contacts',
    'appActivity':'com.android.contacts.activities.PeopleActivity'
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
driver.implicitly_wait(10)
touch_action = TouchAction(driver)
touch_action.long_press(x=447, y=930).perform()     #Long press
# touch_action.tap(x=447, y=930).perform()          #Tap
time.sleep(6)
driver.back()

#----------------Drag and Drop------------ 
import time
from appium import WebDriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from appium.options.common.touch_action import TouchAction
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'in.appium.android.apis',
    'appActivity':'.ApiDemos'
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Views")').click() 
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Drag and Drop")').click() 
element1 = driver.find_element(By.ID,'io.appium.android.apis:id/drag_dot_3') 
element2 = driver.find_element(By.ID,'io.appium.android.apis:id/drag_dot_2') 
#Perform drag and drop action
touch_action = TouchAction(driver)
touch_action.long_press(el=element1).wait(1000).move_to(el=element2).release().perform()
time.sleep(5)


#----------------Seek bar------------ 
import time
from appium import WebDriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from appium.options.common.touch_action import TouchAction
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'in.appium.android.apis',
    'appActivity':'.ApiDemos'
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Views")').click() 
#Scroll and find element with the text "Seek bar"
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiScrollable(new UiSelector().scrollable(true).instance(0)).scrollIntoView(new UiSelector().text("Seek bar").instance(0))').click()
seekBar = driver.find_element(By.ID,"io.appium.android.apis:id/seek")
# Get x and y co-ords
x = seekBar.location['x']
y = seekBar.location['y']
end = seekBar.size['width']
moveTo = int(end*0.4) #40%
#Perform drag and action on seekBar
touch_action = TouchAction(driver)
touch_action.press(x=x,y=y).move_to(x=moveTo,y=y).release().perform()
time.sleep(5)

#----------------OTP------------ 
from appium import Webdriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'in.upstox.app',
    'appActivity':'in.upstox.pro.beta.app.UpstoxMainActivity',
    'noReset':True
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
driver.implicitly_wait(10)
driver.find_element(By.ID,"com.google.android.gms:id/cancel").click()
driver.find_element(By.ID,"in.upstox.app:id/InputTextLineField").send_keys("888888")
driver.find_element(By.XPATH,"//android.widget.Button[@text='Continue']").click()
# Start activity using the Appium Python Client
driver.start_activity(package="com.google.android.apps.messaging",activity=".ui.ConversationListActivity")
sms_element = driver.find_element(By.ID,"com.google.android.apps.messaging:id/conversation_snippet")
sms = sms_element.text
OTP = sms[:6]
driver.implicitly_wait(5)
driver.activate_app("in.upstox.app") #Switch to upstox app
otp_field = driver.find_element(By.ID,"in.upstox.app:id/InputTextLineField").send_keys(OTP)
driver.find_element(By.XPATH,"//android.widget.Button[@text='Continue']").click()


#----------------Swipe------------ 
import time
from appium import Webdriver
from appium.options.common import AppiumOptions
from appium.options.common.touch_action import TouchAction
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'noReset':True
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
driver.implicitly_wait(10)
#swipe functions
def swipe_up(driver, duration=1000):
    size = driver.get_window_size()
    start_x = size['width'] // 2
    start_y = int(size['height'] * 0.9)
    end_y = int(size['height'] * 0.2)
    swipe(driver, start_x, start_y, start_x, end_y, duration)
def swipe_down(driver, duration=1000):
    size = driver.get_window_size()
    start_x = size['width'] // 2
    start_y = int(size['height'] * 0.2)
    end_y = int(size['height'] * 0.9)
    swipe(driver, start_x, start_y, start_x, end_y, duration)
def swipe_left(driver, duration=1000):
    size = driver.get_window_size()
    start_x = int(size['width'] * 0.9)
    end_x = int(size['width'] * 0.1)
    y = size['height'] // 2
    swipe(driver, start_x, y, end_x, y, duration)
def swipe_right(driver, duration=1000):
    size = driver.get_window_size()
    start_x = int(size['width'] * 0.1)
    end_x = int(size['width'] * 0.9)
    y = size['height'] // 2
    swipe(driver, start_x, y, end_x, y, duration)

#----------------WebApp------------ 
import time
from appium import Webdriver
from appium.webdriver.common.by import By
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'deviceName':'Demo_Phone',
    'browserName':'chrome'
}
driver = Webdriver.Remote('http://127.0.0.1:4723',desired_caps)
driver.get("http://google.com")

#----------------Hybrid------------ 
from appium import Webdriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from appium.options.common.touch_action import TouchAction
#from selenium.webdriver.common,desired_capabilities import DesiredCapabilities
desired_caps = {
    'platformName':'Android',
    'platformVersion':'13',
    'deviceName':'Demo_Phone',
    'appPackage':'in.appium.android.apis',
    'appActivity':'.ApiDemos',
    'noReset':True
}
options = AppiumOptions().load_capabilities(desired_caps)
driver = WebDriver.Remote('http://127.0.0.1:4723',options=options)
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Text")').click() 
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Linkify")').click() 
touch_action = TouchAction(driver)
touch_action.tap(x=585,y=732).perform()
driver.implicitly_wait(5)
context_names = driver.context_names    #Context handles
for context in context_names:
    print(context)
driver.switch_to_context("WEBVIEW_chrome")
driver.find_element(By.PARTIAL_LINK_TEXT,"More Information").click() 
driver.implicitly_wait(5)
driver.quit()