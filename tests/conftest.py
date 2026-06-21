import pytest
import os
import csv
from selenium import webdriver

@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    # Tambahan baris ini agar bisa berjalan mulus di GitHub Actions
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(current_dir, ".."))
    html_file_path = os.path.join(project_root, "index.html")
    
    driver.get(f"file:///{html_file_path}")
    yield driver
    driver.quit()

def get_csv_data():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(current_dir, "../data/users.csv")
    rows = []
    with open(csv_path, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(row)
    return rows