# JobScout
Simple Job Search Automation

A Python project that automates LinkedIn login and job search using Selenium.  
It allows you to search for jobs by **keyword** and **location**, and extracts job details such as title, company, location, and job link.  

⚠️ Disclaimer: This project is for **educational purposes only**.  
Scraping LinkedIn may violate their [Terms of Service](https://www.linkedin.com/legal/user-agreement).  
Use responsibly.

---

## ✨ Features
- Automated login with Selenium (credentials via environment variables).
- Search for jobs by keyword and location.
- Scrapes job title, company name, location, link, and tags like "Easy Apply".
- Command-line usage with arguments for keyword and location.

---

## 🚀 Setup

### 1. Clone repo
```bash
git clone https://github.com/YOUR_USERNAME/linkedin-job-scraper.git
cd linkedin-job-scraper
```
### 2. Create virtual environment (recommended)
```bash
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
.venv\Scripts\activate      # Windows
```
### 4. Set environment variables

Before running the script, set your LinkedIn login credentials as environment variables.  
This keeps them safe and prevents storing passwords in the code.

**Linux / macOS:**
```bash
export LINKEDIN_USER="your_email"
export LINKEDIN_PASS="your_password"
```



## ▶️ Usage

Run a job search by keyword and location:

```bash
python main.py -k "Android Developer" -l "Egypt"
```

### 📄 Example Output
```
1. Senior Frontend Developer Angular at DynaSystems (Cairo, Egypt)
   Link: https://www.linkedin.com/jobs/view/4298098154
   Tags: Viewed, Easy Apply
```
