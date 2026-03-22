# 🧪 Selenium WebDriver Automation Framework (Python)

A modular, production-grade test automation framework built with **Selenium WebDriver + Pytest + Cucumber BDD (Behave)**, integrated with a **Jenkins CI/CD pipeline**. Targets cross-browser, real-world e-commerce flows on [Books to Scrape](http://books.toscrape.com) — a safe, public sandbox site.

---

## 📁 Project Structure

```
selenium-qa-framework/
│
├── tests/                        # Pytest test suites
│   ├── test_homepage.py          # Homepage load, title, nav tests
│   ├── test_actions.py           # Actions Class — hover, drag, keyboard
│   ├── test_select.py            # Select Class — dropdown handling
│   ├── test_alerts.py            # Alert / JS dialog handling
│   └── test_integration.py       # End-to-end user journey tests
│
├── pages/                        # Page Object Model (POM)
│   ├── base_page.py              # Base class — shared WebDriver methods
│   ├── home_page.py              # Homepage locators + actions
│   ├── catalogue_page.py         # Book catalogue page
│   └── product_page.py           # Individual book/product page
│
├── utils/                        # Reusable helpers
│   ├── driver_factory.py         # WebDriver setup (Chrome/Firefox/Edge)
│   ├── wait_helper.py            # Explicit wait wrappers
│   └── logger.py                 # Logging utility
│
├── config/
│   └── config.py                 # URLs, timeouts, browser config
│
├── features/                     # Cucumber BDD (Behave)
│   ├── homepage.feature          # BDD feature files (Given-When-Then)
│   └── steps/
│       └── homepage_steps.py     # Step definitions
│
├── reports/                      # Auto-generated HTML test reports
│   └── .gitkeep
│
├── .github/
│   └── workflows/
│       └── ci.yml                # GitHub Actions CI pipeline
│
├── Jenkinsfile                   # Jenkins CI/CD pipeline definition
├── requirements.txt              # Python dependencies
├── conftest.py                   # Pytest fixtures (driver setup/teardown)
├── pytest.ini                    # Pytest configuration
└── README.md
```

---

## 🛠️ Tech Stack & Why Each Tool Was Chosen

| Tool | Why This, Not Something Else |
|---|---|
| **Selenium WebDriver** | Industry standard; LambdaTest, BrowserStack, Sauce Labs all run on it. Direct relevance for cross-browser cloud testing jobs. |
| **Python** | Fastest to write clean test logic; Pytest is far more powerful than unittest. Java was the old default, Python is the modern standard. |
| **Pytest** | Better than unittest — fixtures, parameterization, plugins, HTML reports all built-in. Every serious team uses Pytest. |
| **Page Object Model (POM)** | Separates test logic from UI locators. When the UI changes, you fix ONE file, not 20 tests. Industry-required pattern. |
| **Behave (Cucumber BDD)** | Business-readable tests. Non-technical stakeholders (POs, BAs) can read and validate test scenarios without coding knowledge. |
| **WebDriver APIs** | Actions Class (hover, drag), Select Class (dropdowns), Alert handling — these are the 3 APIs every SDET interview asks about. |
| **Explicit Waits** | Never use `time.sleep()`. Explicit waits are faster, reliable, and don't cause flaky tests. |
| **Jenkins + Jenkinsfile** | Most companies still run Jenkins for CI. Having a real Jenkinsfile shows you understand pipeline-as-code. |
| **GitHub Actions** | Modern alternative to Jenkins; runs free on GitHub. Shows you know both old and new CI/CD. |
| **books.toscrape.com** | Safe public sandbox, no login needed, stable, has dropdowns/pagination/navigation — covers all test scenarios without ToS issues. |

---

## ⚙️ Setup & Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/selenium-qa-framework.git
cd selenium-qa-framework
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run all tests
```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

### 5. Run a specific test file
```bash
pytest tests/test_actions.py -v
```

### 6. Run BDD (Behave) tests
```bash
behave features/
```

### 7. Run on a specific browser
```bash
pytest tests/ -v --browser=firefox
```

---

## 📊 What Gets Tested

| Module | Test Coverage |
|---|---|
| Homepage | Page title, navigation links, search bar presence |
| Actions Class | Mouse hover on category nav, keyboard shortcuts |
| Select Class | Genre dropdown — select by value, index, visible text |
| Alert Handling | JS alert accept, dismiss, getText |
| Integration | Browse → Select genre → Open book → Verify details |

---

## 🔁 CI/CD Pipeline

Every `git push` to `main`:
1. GitHub Actions spins up Ubuntu runner
2. Installs Chrome + ChromeDriver
3. Runs full Pytest suite in headless mode
4. Uploads HTML report as build artifact

Jenkins pipeline (for local/enterprise use):
1. Pulls latest code from GitHub
2. Installs dependencies
3. Executes tests
4. Archives HTML report

---

## 📌 Resume Relevance

This project directly demonstrates:
- ✅ Selenium WebDriver (Python)
- ✅ WebDriver APIs — Actions Class, Select Class, Alert
- ✅ QA Framework (Pytest + POM)
- ✅ Unit and Integration Tests
- ✅ Cucumber BDD (Behave)
- ✅ Jenkins CI/CD pipeline
- ✅ DevOps tools (GitHub Actions)
- ✅ Bug tracking mindset (structured assertions + logging)

---

## 👤 Author

**Aniket Srivastava** — QA / SDET Engineer  
[LinkedIn](https://www.linkedin.com/in/aniket-srivastava-619475223/) | [Portfolio](https://aniket-2827.netlify.app/)
