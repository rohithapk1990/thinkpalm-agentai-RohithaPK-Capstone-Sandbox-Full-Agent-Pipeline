# SauceDemo Test Automation

## Prerequisites
- Python 3.8 or higher
- pip package manager

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Install Playwright Browsers
```bash
playwright install
```

## Running Tests

### Option 1: Run All Tests with pytest
```bash
pytest test_saucedemo.py -v
```

### Option 2: Run Individual Test Functions
```bash
# Run complete shopping flow test
pytest test_saucedemo.py::test_complete_shopping_flow -v

# Run invalid login test
pytest test_saucedemo.py::test_invalid_login -v

# Run locked out user test
pytest test_saucedemo.py::test_locked_out_user -v
```

### Option 3: Run Directly with Python
```bash
python test_saucedemo.py
```

## Test Configuration

### Headless Mode (Default)
Tests run in headless mode by default. To run with visible browser:

```bash
pytest test_saucedemo.py -v --headed
```

### Different Browsers
```bash
# Run with Firefox
pytest test_saucedemo.py -v --browser firefox

# Run with WebKit
pytest test_saucedemo.py -v --browser webkit
```

### Slow Motion (for debugging)
```bash
pytest test_saucedemo.py -v --slowmo 1000
```

## Test Reports

### Generate HTML Report
```bash
pytest test_saucedemo.py -v --html=report.html --self-contained-html
```

### Generate JUnit XML Report
```bash
pytest test_saucedemo.py -v --junitxml=report.xml
```

## Troubleshooting

### Common Issues

1. **Browser Installation Error**
   ```bash
   playwright install --force
   ```

2. **Permission Issues**
   ```bash
   # Run as administrator on Windows
   playwright install
   ```

3. **Network Timeout**
   - Check internet connection
   - Increase timeout in test script

4. **Element Not Found**
   - Verify SauceDemo is accessible
   - Check if selectors are still valid

### Debug Mode
Add breakpoints to debug:
```python
import pdb; pdb.set_trace()
```

### Logging
Tests automatically generate logs. Check console output for detailed information.

## Test Data

### Valid Credentials
- Username: `standard_user`
- Password: `secret_sauce`

### Invalid Credentials
- Username: `invalid_user`
- Password: `wrong_password`

### Locked Out User
- Username: `locked_out_user`
- Password: `secret_sauce`

## Expected Results

All tests should pass and display:
```
=== 3 passed in XX.XXXs ===
```

## File Structure
```
Suacedemo/
  test_saucedemo.py    # Main test file
  requirements.txt     # Python dependencies
  README.md           # This file
```
"# MiniProject" 
"# MinProject" 
"# thinkpalm-agentai-Rohitha-PK-Capstone-Sandbox-Full-Agent-Pipeline" 
"# thinkpalm-agentai-RohithaPK-Capstone-Sandbox-Full-Agent-Pipeline" 
