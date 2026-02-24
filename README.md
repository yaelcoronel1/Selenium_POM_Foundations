# POM_Foundations

## Overview
POM_Foundations is a foundational UI test automation project implemented in **Python** using **Selenium WebDriver** and **pytest**. The repository demonstrates the Page Object Model (POM) design pattern at a foundations level and provides a clean, easy-to-follow structure for UI test automation.

## Contents (precise)
The repository contains the following notable files and folders:

- `.gitignore`
- `PyCharmMiscProject/POM_Project/src/PageObject/Pages/HomePage.py`
- `PyCharmMiscProject/POM_Project/test/__init__.py`
- `PyCharmMiscProject/POM_Project/test/config.py`
- `PyCharmMiscProject/POM_Project/test/scripts/__init__.py`
- `PyCharmMiscProject/POM_Project/test/scripts/conftest.py`
- `PyCharmMiscProject/POM_Project/test/scripts/test_alert.py`
- `PyCharmMiscProject/POM_Project/test/scripts/test_dropdown.py`
- `PyCharmMiscProject/POM_Project/test/scripts/test_input.py`
- `PyCharmMiscProject/POM_Project/test/scripts/test_window.py`
- `PyCharmMiscProject/assets/style.css`
- `PyCharmMiscProject/pytest.ini`

## Logical project layout
```
<repo-root>/
├── PyCharmMiscProject/
│   └── POM_Project/
│       ├── src/
│       │   └── PageObject/
│       │       └── Pages/
│       │           └── HomePage.py
│       └── test/
│           ├── config.py
│           └── scripts/
│               ├── conftest.py
│               ├── test_alert.py
│               ├── test_dropdown.py
│               ├── test_input.py
│               └── test_window.py
├── .gitignore
├── pytest.ini
└── README.md
```

## Component responsibilities

### Page objects
Page object classes are located under `src/PageObject/Pages`. These classes encapsulate element locators and interaction methods for individual pages. The Page Object Model pattern centralizes UI element logic and interaction flows to improve test maintainability and readability.

### Test scripts
Test cases are implemented using pytest and are found under `test/scripts`. Test files are organized by feature (alerts, dropdowns, inputs, window handling). Tests interact with page objects rather than calling Selenium APIs directly from the test code.

### Test configuration
`test/scripts/conftest.py` provides pytest fixtures responsible for WebDriver setup and teardown, common test configuration, and any shared fixtures required by multiple tests. `pytest.ini` contains pytest configuration options used when running the test suite.

## Dependencies
Imports across the codebase include: `pytest`, `selenium`, `urllib3`. The minimum recommended packages and pinned versions for reproducible environments are provided in `requirements.txt`:

```
selenium==4.11.2
pytest==7.4.0
# Optional: webdriver-manager==3.8.5
```

If `webdriver-manager` is not used, the appropriate browser driver (for example, ChromeDriver for Chrome) must be installed and available on the system PATH, or the driver path must be provided in the WebDriver fixture configuration.

## Browser and WebDriver notes
The codebase contains references to Chrome WebDriver. Ensure that the ChromeDriver binary matches the installed Chrome browser version. Alternatively, consider adding `webdriver-manager` to the dependency list to automate driver resolution.

## Environment setup and execution

### Create and activate a virtual environment
```bash
python -m venv venv
# macOS / Linux
source venv/bin/activate
# Windows (CMD)
venv\Scripts\activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```

If `requirements.txt` is not present, install minimal dependencies manually:
```bash
pip install selenium pytest
```

#

## Python dependencies

This project includes a `requirements.txt` file at the repository root to define the Python packages needed to run the test suite.

Contents of `requirements.txt`:
```
selenium==4.11.2
pytest==7.4.0
# webdriver-manager==3.8.5 (optional)
```

Install dependencies using:
```bash
pip install -r requirements.txt
```

If `webdriver-manager` is not used, ensure that a compatible browser driver (for example ChromeDriver for Chrome) is installed and available on the system PATH.

## Run the test suite
From the repository root, execute:
```bash
pytest -q
```

To run a specific test file, execute:
```bash
pytest PyCharmMiscProject/POM_Project/test/scripts/test_alert.py -q
```
