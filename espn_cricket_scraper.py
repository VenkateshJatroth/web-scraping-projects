import pandas as pd
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time

driver = uc.Chrome(version_main=145)
driver.get("https://www.espncricinfo.com/records/trophy/averages-batting/icc-men-s-t20-world-cup-89?team=6")
print("Collecting data......")
time.sleep(10)

rows = driver.find_elements(By.CSS_SELECTOR,'tbody tr')
# For each row get the cells
all_players = []
for row in rows:
    try:

        cells = row.find_elements(By.TAG_NAME,'td')
        name = cells[0].find_element(By.TAG_NAME,'a').get_attribute('title')
        runs = cells[5].text
        average = cells[7].text

        all_players.append({
            "Name": name,
            "Runs": float(runs),
            "Average": float(average) if average != '-' else 0.0,
            "Team": 6
        })
    except Exception as e:
        print(f"Error occurred:  ")
        print("Continuing...")
        continue

df = pd.DataFrame(all_players)
df.to_excel('players.xlsx', index=False)
print("\n All players saved in Excel")
driver.quit()


