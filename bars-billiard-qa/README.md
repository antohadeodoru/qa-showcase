
# Bars Billiard Club — QA Showcase

Manual and automated functional testing of the Bars Billiard Club website.

**Target:** [bars-billiard-saratov.ru](https://bars-billiard-saratov.ru/)

## Technology Stack

- Python 3.15
- pytest
- Playwright
- GitHub Actions
- Chrome DevTools

## Test Environment

| Environment | Configuration |
|---|---|
| Local OS | Windows 11 |
| CI Environment | Ubuntu |
| Browser | Chromium |
| Execution Mode | Headless / Headed |

## Manual Testing

- Exploratory testing
- Functional testing
- DOM and network inspection
- Defect reporting
- UX evaluation

### Results

| Artifact | Count |
|---|---:|
| Reported Defects | 5 |
| Proposed Enhancements | 5 |

- [Bug Reports](./BUG_REPORTS.md)
- [Enhancement Proposals](./ENHANCEMENTS.md)

## Automated Testing

The automation suite covers core website functionality using Python, pytest, and Playwright.

| Test Suite | Coverage | Test Cases |
|---|---|---:|
| Smoke | Homepage availability, title, and heading | 3 |
| Navigation | Internal navigation and Live page | 10 |
| FAQ | Initial state, expansion, and collapse | 8 |
| **Total** | | **21** |

### Automation Features

- Parametrized test cases
- Reusable pytest fixtures
- Centralized base URL configuration
- CSS and accessibility-based locators
- Playwright auto-waiting and assertions
- Independent browser sessions
- Continuous integration


## Installation

### Clone the repository

```bash
git clone https://github.com/antohadeodoru/qa-showcase.git
cd qa-showcase/bars-billiard-qa
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Test Execution

Run all tests:

```bash
pytest
```

Run tests in headed mode:

```bash
pytest --headed
```

Run a specific test suite:

```bash
pytest -k smoke
pytest -k navigation
pytest -k faq
```

Run tests with detailed diagnostics:

```bash
pytest -v --tb=long
```

## Continuous Integration

GitHub Actions automatically executes the automated test suite on every push to the main branch.

The workflow can also be triggered manually.

[View workflow runs](https://github.com/antohadeodoru/qa-showcase/actions)

## Known Limitations

- Automated coverage is currently limited to Chromium.
- Tests depend on the availability of the live website.
- VPN and proxy configurations may affect website connectivity.
- Backend and database testing are outside the current project scope.
