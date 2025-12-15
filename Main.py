from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.relative_locator import locate_with
import time

# Setup: change 'chrome' to 'firefox' if needed
def setup_driver():
  options = webdriver.ChromeOptions()
  options.add_argument("--start-maximized") 
  driver = webdriver.Chrome(options=options)
  return driver


def focus_element(driver, element):
  ActionChains(driver).scroll_to_element(element).perform()


def navigate_to_tee_times(driver, url, desiredTime, month, day, year):
  driver.get(url)

  try:
    # Wait for the form fields to load
    WebDriverWait(driver, 10).until(
      EC.presence_of_element_located((By.ID, "navbar-collapse"))
    )

    driver.find_element(By.LINK_TEXT, "Book Your Tee Time").click()

    driver.find_element(By.LINK_TEXT, "Lions Municipal Golf Course").click()

    WebDriverWait(driver, 10).until(
      EC.presence_of_element_located((By.ID, "grwebsearch_nextgenheader"))
    )

    #now fill out the tee time form 

    # inputs desired start time
    print("Tee Times have loaded")

    timeStart = driver.find_element(By.CLASS_NAME, "timepicker__input")
    timeStart.clear()
    
    timeStart.send_keys(desiredTime) # put an additional enter key if you want the EARLIEST times
    timeStart.send_keys(Keys.ENTER)

    driver.find_element(By.ID, "grwebsearch_nextgenheader").click()

    print(f"Tee Times starting at {desiredTime}")

    time.sleep(5)

    # inputs desired date
    dateField = driver.find_element(By.ID, "begindate_vm_4_button")
    focus_element(driver, driver.find_element(By.ID, "grwebsearch_buttonreset"))
    dateField.click()

    # finds month and year
    monthYearHeader = driver.find_element(By.ID, "begindate_vm_4_calendar_title")

    while monthYearHeader.text != month + " " + year:
      driver.find_element(locate_with(By.CLASS_NAME, "datepicker-header__button").to_right_of(monthYearHeader)).click()
    
    # selects day
    dayList = driver.find_elements(By.CLASS_NAME, "datepicker-calendar__cell.datepicker-calendar__day")
    for dayButton in dayList:
      if dayButton.text == day:
        dayButton.click()
        break
    
    print(f"Tee Times on {month}, {day} {year}")
    
    # searches
    driver.find_element(By.ID, "grwebsearch_buttonsearch").click()

    
    WebDriverWait(driver, 10).until(
      EC.presence_of_element_located((By.CLASS_NAME, "result-header__count"))
    )

    print(driver.find_element(By.CLASS_NAME, "result-header__count").text)

    # get actual Tee Time
    WebDriverWait(driver, 10).until(
      EC.element_to_be_clickable((By.CLASS_NAME, "button.success.instant-overlay.cart-button.cart-button--state-icon"))
    )
    driver.find_element(By.CLASS_NAME, "button.success.instant-overlay.cart-button.cart-button--state-icon").click()
    
    # gets the actual teetime
    WebDriverWait(driver, 10).until(
      EC.presence_of_element_located((By.ID, "processingprompts_guestinfogroup"))
    )

    teeTimeToBeReserved = driver.find_element(By.ID, "processingprompts_header").text
    print(teeTimeToBeReserved)

    driver.find_element(By.ID, "processingprompts_dailyfirstname").send_keys("Marc")
    driver.find_element(By.ID, "processingprompts_dailylastname").send_keys("Miller")
    driver.find_element(By.ID, "processingprompts_dailyphone").send_keys("5126387372")
    driver.find_element(By.ID, "processingprompts_dailyemail").send_keys("marcm6530@gmail.com")

    driver.find_element(By.ID, "processingprompts_buttononeclicktofinish").click()

    print("Check your email, Tee Time has been booked")
    return True
  
  except Exception as e:
    print("There was an Error")
    print("Tee Time Not avalible yet\n")
    return False



# Main entry
if __name__ == "__main__":
  
  while time.localtime().tm_hour != 6:
    time.sleep(60)
    print(time.localtime().tm_min)

  driver = setup_driver()

  while navigate_to_tee_times(driver, "https://www.austintexas.gov/department/lions-municipal-course", "7:00 am", "July", "25", "2025") == False:
    if time.localtime().tm_hour > 7:
      print("try again tonight...")
      break
    else:
      time.sleep(60)

    driver.quit()
    driver = setup_driver()
