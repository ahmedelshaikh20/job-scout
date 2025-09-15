import argparse
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/login")


parser = argparse.ArgumentParser(description="LinkedIn Job Search Automation")
parser.add_argument("-k", "--keyword", required=True, help="Job keyword (e.g. 'Android Developer')")
parser.add_argument("-l", "--location", required=True, help="Job location (e.g. 'Egypt')")
args = parser.parse_args()


#Getting Saved Credentials
username = os.getenv("LINKEDIN_USER")
password = os.getenv("LINKEDIN_PASS")

if not username or not password:
    raise ValueError("Missing LinkedIn credentials! Set LINKEDIN_USER and LINKEDIN_PASS.")

user_input = driver.find_element(By.ID, "username")
pass_input = driver.find_element(By.ID, "password")

user_input.send_keys(username)
pass_input.send_keys(password)
pass_input.send_keys(Keys.RETURN)

time.sleep(5)




def search_jobs(keyword: str, location: str, driver):
  # Go to LinkedIn Jobs page
  driver.get("https://www.linkedin.com/jobs/")

  # Wait for the search bar
  wait = WebDriverWait(driver, 10)
  search_box = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "input[data-testid='typeahead-input']"))
  )

  # Clear and enter keyword
  search_box.clear()
  search_box.send_keys(keyword)

  # --- Location box ---
  location_box = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='City, state, or zip code']"))
  )
  location_box.clear()
  location_box.send_keys(location)

  location_box.send_keys(Keys.RETURN)

  time.sleep(5)  # wait for results


  # Collect job cards
  job_cards = driver.find_elements(By.CSS_SELECTOR, "div.job-card-container")

  results = []
  for job in job_cards[:10]:
    try:
      title = job.find_element(By.CSS_SELECTOR, "a.job-card-container__link").text
      company = job.find_element(By.CSS_SELECTOR, ".artdeco-entity-lockup__subtitle").text
      location = job.find_element(By.CSS_SELECTOR, ".job-card-container__metadata-wrapper li").text
      link = job.find_element(By.CSS_SELECTOR, "a.job-card-container__link").get_attribute("href")
      results.append({
        "title": title,
        "company": company,
        "location": location,
        "link": link
      })
    except:
      continue

  return results



jobs = search_jobs(args.keyword, args.location, driver)

for idx, job in enumerate(jobs, start=1):
    print(f"{idx}. {job['title']} at {job['company']} ({job['location']})")
    print(f"   Link: {job['link']}")
