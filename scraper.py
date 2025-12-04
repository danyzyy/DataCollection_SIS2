from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from webdriver_manager.chrome import ChromeDriverManager

# Настройка WebDriver
driver = webdriver.Chrome(ChromeDriverManager().install())

# Перейти на сайт
driver.get("https://www.booking.com/index.ru.html")

# Дать время для рендеринга JavaScript
time.sleep(5)

# Прокрутка страницы для подгрузки динамического контента
body = driver.find_element(By.TAG_NAME, 'body')
for _ in range(10):  # 10 прокруток вниз
    body.send_keys(Keys.PAGE_DOWN)
    time.sleep(2)

# Извлечение данных
hotels = driver.find_elements(By.CLASS_NAME, "sr_property_block")
hotel_data = []
for hotel in hotels:
    name = hotel.find_element(By.CLASS_NAME, "sr-hotel__name").text
    price = hotel.find_element(By.CLASS_NAME, "bui-price-display__value").text
    hotel_data.append({"name": name, "price": price})

# Закрыть драйвер
driver.quit()

# Вывод данных
print(hotel_data)
