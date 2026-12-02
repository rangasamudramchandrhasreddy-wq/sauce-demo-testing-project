# SauceDemo QA Automation

A beginner-friendly UI testing project for the public [SauceDemo](https://www.saucedemo.com/) practice website. It combines Selenium and Pytest automated checks with manual test cases and a defect-reporting template.

The project is intended as a fresher portfolio example: tests and page classes are short and readable, and assertions check visible outcomes. The manual cases and defect log are templates for future execution; they do not claim that manual testing or defect discovery has taken place.

## What is covered

- Successful login, invalid credentials, and the locked-out demo account.
- Adding a product to the cart and removing it.
- Completing checkout and checking the order confirmation.
- Explicit waits for page elements and results.
- XPath locators for the login error and product actions.
- Manual test cases and a reusable defect report template.

The tests use SauceDemo's published demo accounts and do not contain personal credentials. The public website or its content may change; run these checks only against the public demo or another environment you are authorized to test.

## Requirements

- Python 3.9 or newer
- PyCharm Community or Professional
- Google Chrome installed
- Internet access to reach SauceDemo and, on first run, allow Selenium Manager to obtain a compatible ChromeDriver

## Open and set up in PyCharm

1. Clone or download this repository and open its project folder in PyCharm.
2. Select **Settings/Preferences → Project → Python Interpreter** and create a project virtual environment (or use PyCharm's prompt to create one).
3. Open the PyCharm terminal and install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Run the tests from PyCharm's terminal, or right-click a test file and choose **Run 'pytest in ...'**. PyCharm should detect `pytest.ini` and the selected project interpreter.

## Run the tests

From the project directory:

```bash
python -m pytest
```

By default, Chrome runs headlessly. Set `HEADLESS=false` to see the browser window:

```powershell
$env:HEADLESS = "false"
python -m pytest
```

On macOS/Linux, use `HEADLESS=false python -m pytest`. Set `SAUCEDEMO_URL` to test an authorized compatible deployment rather than the public default:

```powershell
$env:SAUCEDEMO_URL = "https://www.saucedemo.com/"
python -m pytest
```

The first live run requires an internet connection and a working Chrome installation. Selenium Manager handles the matching driver automatically; no separate driver download or hard-coded local path is needed.

## Project structure

```text
.
├── pages/                    # Small Page Object classes and locators
├── tests/                    # Pytest UI tests
├── test_cases/
│   └── manual_test_cases.md  # Manual cases with steps and expected results
├── defect_reports/
│   ├── README.md            # How to record a confirmed defect
│   └── defect_report_template.md
├── conftest.py               # Browser and URL fixtures
├── pytest.ini
└── requirements.txt
```

## Test data and scope

The suite uses the SauceDemo-published `standard_user` and `locked_out_user` accounts with the public demo password `secret_sauce`. These are sample credentials documented for this practice site, not secrets. Tests do not make purchases or use payment details beyond SauceDemo's placeholder checkout form.

This is a focused UI regression sample, not exhaustive coverage. It does not test all account types, browsers, accessibility, performance, API behavior, or production systems. Test status should be recorded only after the test was actually run, and defect reports should be based on reproducible observations.
