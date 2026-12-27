# Sauce demo playwright python framework

This is a small, end-to-end automation testing demo built using Python and Playwright, targeting the demo e-commerce store SauceDemo.

Note: A falling scenario exists in purpose. This scenario is indeed a bug!
<img width="1816" height="340" alt="image" src="https://github.com/user-attachments/assets/3e54ee20-1d67-4024-a27a-670c2fa73a4f" />
<img width="1917" height="877" alt="image" src="https://github.com/user-attachments/assets/745c245f-d0fe-4fb0-98be-fbbcac9fa739" />

## 🚀 Features

1. Automated Login Flow: Tests standard users, locked-out users, and performance glitch users.
2. Shopping Cart Operations: Adds items to the cart, verifies item details, and removes items.
3. Checkout Process: Fills out checkout information and completes a successful order.

## 🛠️ Prerequisites

Make sure you have the following installed on your machine:
-   Python (version 3.8 or higher)
-   pip (Python package manager)

## 📦 Installation & Setup

1. Clone the repository:
```bash
git clone <REPO_LINK>
cd sauce-demo-playwright-python-framework
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
```
**- On Windows, run in Powershell:**
```bash
venv\Scripts\activate
```
**- On macOS/Linux, run in Terminal:**
```bash
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install pytest playwright
```

4. Install Playwright browsers:
```bash
playwright install
```

## 🏃‍♂️ Running the Tests

To run the demo script or test suite, use the following commands:

Run all tests (headless mode):
```bash
pytest
```

Run tests with the browser UI visible (headed mode):
```bash
pytest --headed
```

Run a specific test file:
```bash
pytest tests/test_checkout.py
```


## 📊 See the results in Allure report

For checking the results in a report, you must:

1. Install allure:
```bash
npm install -g allure-commandline
```

2. Run the tests, and clean the allure folder:
```bash
pytest --alluredir=allure-results --clean-alluredir  
```

3. Run the allure server, to check the results:
```bash
allure serve allure-results
```
This report includes screenshots on failure!
<img width="1917" height="872" alt="image" src="https://github.com/user-attachments/assets/20008d5f-da0f-4b58-8d90-aea303c03434" />

## 💡 Credentials Used for Testing

Saucedemo provides built-in user accounts for testing purposes.
