# SauceDemo Test Automation Project

## Project Overview

This is a comprehensive test automation framework for SauceDemo (https://www.saucedemo.com/) built with Playwright and Python. The project includes BDD/Gherkin test cases, automated test scripts, coverage analysis, and a UI mockup for test generation.

## Project Structure

```
Suacedemo/
  README_PROJECT.md           # This file
  requirements.txt            # Python dependencies
  test_saucedemo.py          # Original test script (fixed)
  
  features/                   # BDD/Gherkin test cases
    login.feature            # Login functionality tests
    shopping_cart.feature    # Shopping cart operations tests
    logout.feature           # Logout functionality tests
    
  tests/playwright/          # Playwright Python test scripts
    page_objects.py          # Page Object Model classes
    test_login.py            # Login test suite
    test_shopping_cart.py    # Shopping cart test suite
    test_logout.py           # Logout test suite
    
  reports/                   # Test reports and analysis
    coverage_analysis.md     # Comprehensive coverage gap analysis
    
  ui_mockup.html            # Web UI mockup for test generation
```

## Features Implemented

### 1. BDD/Gherkin Test Cases
- **Login Scenarios**: Valid login, invalid login, locked out user, empty credentials
- **Shopping Cart Scenarios**: Add products, remove products, navigate cart, empty cart
- **Logout Scenarios**: Logout from different pages, session persistence, complete flow

### 2. Playwright Python Scripts
- **Page Object Model**: Clean separation of page logic
- **Test Fixtures**: Reusable setup/teardown
- **Error Handling**: Comprehensive exception handling
- **Logging**: Detailed test execution logs

### 3. Coverage Analysis
- **Current Coverage**: ~30% estimated coverage
- **Gap Analysis**: 40+ identified coverage gaps
- **Prioritization**: High/medium/low priority recommendations
- **Risk Assessment**: Business impact analysis

### 4. UI Mockup
- **Modern Design**: Responsive, gradient-based UI
- **Interactive Elements**: Generate buttons with loading states
- **Output Sections**: Organized display of test assets
- **Sample Data**: Pre-populated for demonstration

## Quick Start

### Prerequisites
- Python 3.8 or higher
- Visual Studio Build Tools (for Windows)
- Git

### Installation

1. **Clone/Download the project**
   ```bash
   cd Suacedemo
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers**
   ```bash
   playwright install
   ```

### Running Tests

#### Option 1: Run Original Test Script
```bash
python test_saucedemo.py
```

#### Option 2: Run New Test Suites
```bash
# Run all tests
pytest tests/playwright/ -v

# Run specific test suites
pytest tests/playwright/test_login.py -v
pytest tests/playwright/test_shopping_cart.py -v
pytest tests/playwright/test_logout.py -v
```

#### Option 3: Run with Different Browsers
```bash
# Firefox
pytest tests/playwright/ -v --browser firefox

# WebKit
pytest tests/playwright/ -v --browser webkit

# Headed mode (visible browser)
pytest tests/playwright/ -v --headed
```

### Viewing the UI Mockup

Open `ui_mockup.html` in your web browser:
```bash
# Option 1: Double-click the file
# Option 2: Use Python's built-in server
python -m http.server 8000
# Then visit http://localhost:8000/ui_mockup.html
```

### Viewing the AI Test Assistant UI

Open `index.html` in your web browser:
```bash
# Option 1: Double-click the file
# Option 2: Use Python's built-in server
python -m http.server 8000
# Then visit http://localhost:8000/index.html
```

### Viewing the AI Test Assistant (OpenRouter)

Open `ai_test_assistant.html` in your web browser:
```bash
# Option 1: Double-click the file
# Option 2: Use Python's built-in server
python -m http.server 8000
# Then visit http://localhost:8000/ai_test_assistant.html
```

## Test Execution Results

### Expected Output
All tests should pass and display:
```
=== 12 passed in XX.XXXs ===
```

### Test Coverage
- **Login Tests**: 4 scenarios
- **Shopping Cart Tests**: 5 scenarios  
- **Logout Tests**: 4 scenarios
- **Total**: 13 test scenarios

## Coverage Analysis Highlights

### Current Strengths
- Complete login flow testing
- Comprehensive cart operations
- Session management validation
- Error scenario coverage

### Identified Gaps
- Checkout process (high priority)
- Product sorting/filtering (medium priority)
- Performance testing (medium priority)
- Security testing (medium priority)
- Cross-browser testing (low priority)

### Recommendations
1. **Immediate**: Implement checkout flow tests
2. **Short-term**: Add product sorting and error handling
3. **Long-term**: Implement performance and security testing

## Technical Implementation

### Page Object Model
```python
# Clean separation of concerns
class LoginPage:
    def login(self, username, password): ...
    
class InventoryPage:
    def add_product_to_cart(self, product): ...
    
class CartPage:
    def remove_product_from_cart(self, product): ...
```

### Test Structure
```python
class TestLogin:
    def test_successful_login(self): ...
    def test_invalid_login(self): ...
    def test_locked_out_user(self): ...
```

### Error Handling
```python
try:
    # Test logic
    assert expected_condition
except Exception as e:
    logger.error(f"Test failed: {str(e)}")
    raise
```

## Configuration

### Environment Variables
```bash
# Optional: Set base URL
export BASE_URL=https://www.saucedemo.com

# Optional: Set browser
export BROWSER=chromium
```

### Test Data
- **Valid User**: standard_user / secret_sauce
- **Locked User**: locked_out_user / secret_sauce
- **Invalid**: invalid_user / wrong_password

## Troubleshooting

### Common Issues

1. **Visual Studio Build Tools Error**
   - Install from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Select "C++ build tools" workload

2. **Browser Installation Error**
   ```bash
   playwright install --force
   ```

3. **Strict Mode Violation**
   - Fixed in updated scripts with `.first()` selectors

4. **Element Not Found**
   - Check SauceDemo site accessibility
   - Verify selectors are still valid

### Debug Mode
```python
# Add breakpoints for debugging
import pdb; pdb.set_trace()

# Run with slow motion for visual debugging
pytest tests/playwright/ -v --slowmo 1000
```

## Continuous Integration

### GitHub Actions Example
```yaml
name: Playwright Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          playwright install
      - name: Run tests
        run: pytest tests/playwright/ -v
```

## Performance Metrics

### Test Execution Time
- **Login Tests**: ~15 seconds
- **Cart Tests**: ~25 seconds
- **Logout Tests**: ~20 seconds
- **Total**: ~60 seconds

### Browser Resource Usage
- **Memory**: ~200MB per browser instance
- **CPU**: ~15% during test execution

## Future Enhancements

### Planned Features
1. **Parallel Test Execution**
2. **HTML Test Reports**
3. **Screenshot Capture on Failure**
4. **API Testing Integration**
5. **Mobile Testing Support**

### Scalability
- **CI/CD Integration**: Jenkins, GitHub Actions, Azure DevOps
- **Test Data Management**: External test data sources
- **Reporting**: Allure, TestRail integration

## Contributing

### Adding New Tests
1. Create feature file in `features/`
2. Implement page objects in `page_objects.py`
3. Add test methods in appropriate test file
4. Update coverage analysis

### Code Standards
- Follow PEP 8 for Python code
- Use descriptive variable names
- Add comprehensive logging
- Include docstrings for methods

## OpenRouter API Configuration

### AI Test Automation Assistant
The project includes an AI-powered Test Automation Assistant UI that uses OpenRouter API for generating test cases, Playwright scripts, and coverage analysis.

### Configuration
Create a `.env` file in the project root with the following configuration:

```bash
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=openai/gpt-3.5-turbo
```

### Current Setup
- **API Endpoint**: `https://openrouter.ai/api/v1/chat/completions`
- **Model**: `openai/gpt-3.5-turbo`
- **Max Tokens**: 2000
- **Temperature**: 0.7

### Features
- **Gherkin Test Cases**: BDD format with positive/negative scenarios
- **Playwright Scripts**: Python automation with Page Object Model
- **Coverage Analysis**: Comprehensive gap analysis and recommendations
- **Excel Export**: Download generated content in Excel format

### Usage
1. Open `index.html` in a web browser
2. Configure API key in `.env` file
3. Select module and describe feature
4. Generate test cases, scripts, or coverage reports
5. Export results to Excel if needed

## Support

### Documentation
- Playwright Documentation: https://playwright.dev/python/
- pytest Documentation: https://docs.pytest.org/
- SauceDemo Site: https://www.saucedemo.com/

### Contact
For issues or questions regarding this test automation framework, please refer to the project documentation or create an issue in the project repository.

---

**Note**: This project is for demonstration and educational purposes. The test automation framework can be adapted for other e-commerce applications with similar functionality.
