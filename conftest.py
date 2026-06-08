import pytest
from selenium import webdriver

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    
    # Maximize browser window
    driver.maximize_window()
    
    yield driver
    driver.quit()