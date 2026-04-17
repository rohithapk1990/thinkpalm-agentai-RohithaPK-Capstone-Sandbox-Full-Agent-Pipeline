# SauceDemo Test Automation Project

## Project Overview

This is a comprehensive test automation framework for SauceDemo (https://www.saucedemo.com/) built with Playwright and Python. The project includes:

- **Traditional Test Automation**: BDD/Gherkin test cases, automated test scripts, coverage analysis
- **AI-Powered Agentic Pipeline**: Complete end-to-end AI automation system with multiple agents, tool-calling architecture, and persistent memory
- **Multiple Interfaces**: CLI and Streamlit web UI for test generation and execution

## Author Information

- **Name**: Rohitha PK
- **Track**: QA / Testing
- **Lab Name**: Capstone Sandbox — Full Agent Pipeline

## Project Details

This project is an AI-powered Agentic pipeline that integrates with OpenRouter API Key for fetching user story description from memory_tool, file_tool, test_runner_tool, report_tool, jira_tool and automatically generates:

- **BDD Test Scenarios**
- **Playwright Automation Scripts**

The system uses a multi-agent architecture including:
- **TestCaseAgent**
- **ScriptAgent**
- **AnalysisAgent**
- **Memory (Persistent Storage)**
- **Jira Integration** (fetch user stories, create tickets for test failures, update status, add comments)

Implemented using:
- **memory/memory.json**
- **MemoryTool**
  - Stores: Feature descriptions, Generated test cases, Scripts, Execution history
- **JiraTool**
  - Fetches user stories from Jira issues (with ADF to plain text conversion)
  - Creates Jira tickets for test failures
  - Updates ticket status
  - Adds comments with test results
- **Working UI and CLI**
  CLI → ui/cli.py
Web UI → ui/streamlit_app.py

## Project Structure

```
Suacedemo/
  README_PROJECT.md           # This file
  README_AGENTIC.md          # Detailed agentic pipeline documentation
  requirements.txt            # Python dependencies
  main.py                    # Entry point for agentic pipeline
  test_saucedemo.py          # Original test script (fixed)
  .vscode/
    settings.json            # VS Code settings for .env file support
  .env                       # Environment variables (API keys)
  screenshots/               # Test execution screenshots

  src/                        # All source code
    features/                 # BDD/Gherkin test cases
      login.feature          # Login functionality tests
      shopping_cart.feature  # Shopping cart operations tests
      logout.feature         # Logout functionality tests
      # Additional generated features:
      add_single_product_to_cart.feature
      add_multiple_products_to_cart.feature
      remove_single_product_from_cart.feature
      remove_multiple_products_from_cart.feature
      final_logout.feature

    tests/playwright/         # Playwright Python test scripts
      page_objects.py        # Page Object Model classes
      test_login.py          # Login test suite
      test_shopping_cart.py  # Shopping cart test suite
      test_logout.py         # Logout test suite
      # Additional generated test scripts:
      test_add_single_product_to_cart.py
      test_add_multiple_products_to_cart.py
      test_remove_single_product_from_cart.py
      test_remove_multiple_products_from_cart.py
      test_final_logout.py

    agents/                   # AI Agents for test generation
      testcase_agent.py     # Generates Gherkin test cases
      script_agent.py       # Generates Playwright scripts
      analysis_agent.py     # Analyzes coverage gaps
      __init__.py

    tools/                    # Tool-calling architecture
      memory_tool.py        # Persistent memory storage
      file_tool.py          # File operations
      test_runner_tool.py   # Test execution
      report_tool.py        # Report generation
      jira_tool.py         # Jira integration (create tickets, update status, add comments)
      __init__.py

    orchestrator/             # Pipeline coordination
      pipeline.py           # Main pipeline orchestrator
      __init__.py

    ui/                      # User interfaces
      cli.py                # Command-line interface
      streamlit_app.py      # Streamlit web UI
      __init__.py

    memory/                   # Persistent storage
      memory.json          # Memory database (auto-created)

  reports/                   # Test reports and analysis
    coverage_analysis.md     # Comprehensive coverage gap analysis
```

## Features Implemented

### Traditional Test Automation

#### 1. BDD/Gherkin Test Cases
- **Login Scenarios**: Valid login, invalid login, locked out user, empty credentials
- **Shopping Cart Scenarios**: Add products, remove products, navigate cart, empty cart
- **Logout Scenarios**: Logout from different pages, session persistence, complete flow

#### 2. Playwright Python Scripts
- **Page Object Model**: Clean separation of page logic
- **Test Fixtures**: Reusable setup/teardown
- **Error Handling**: Comprehensive exception handling
- **Logging**: Detailed test execution logs

#### 3. Coverage Analysis
- **Current Coverage**: ~30% estimated coverage
- **Gap Analysis**: 40+ identified coverage gaps
- **Prioritization**: High/medium/low priority recommendations
- **Risk Assessment**: Business impact analysis

### AI-Powered Agentic Pipeline

#### 1. AI Agents
- **TestCaseAgent**: Generates Gherkin test cases from feature descriptions using OpenRouter API
- **ScriptAgent**: Generates Playwright Python scripts from Gherkin scenarios
- **AnalysisAgent**: Analyzes test coverage gaps and provides recommendations

#### 2. Tool-Calling Architecture
- **MemoryTool**: Persistent JSON-based storage for all pipeline data
- **FileTool**: Saves feature files and test scripts to appropriate directories with proper filename sanitization
- **TestRunnerTool**: Executes pytest tests and parses results
- **ReportTool**: Generates HTML, text, and Allure reports
- **JiraTool**: Jira integration for:
  - Fetching user stories from Jira issues with automatic ADF (Atlassian Document Format) to plain text conversion
  - Automatic ticket creation for test failures
  - Status updates
  - Adding comments with test results

#### 3. Pipeline Orchestration
- **Automated Workflow**: Feature description → Test cases → Scripts → Execution → Jira ticket creation (if failures) → Analysis
- **Jira Integration**: Automatic Jira ticket creation for test failures with test results as comments
- **Error Handling**: Graceful fallback templates when API unavailable
- **Memory Persistence**: Stores all runs with feature, test cases, scripts, and coverage analysis

#### 4. User Interfaces
- **CLI Interface**: Command-line tool with generate, run, history, memory, clear commands
- **Streamlit Web UI**: Modern web interface with:
  - Test generation with feature descriptions or Jira user story fetching
  - Jira integration to fetch user stories directly from Jira issues
    - Automatic ADF (Atlassian Document Format) to plain text conversion
    - Display of fetched user story summary and description
    - Editable user story before test generation
  - Test execution with detailed results
  - Execution history tracking
  - Memory statistics
  - Human-readable dropdown labels

#### 5. Complete Test Coverage
- **Login**: Standard login functionality
- **Add Single Product to Cart**: Adding individual products
- **Add Multiple Products to Cart**: Bulk product addition
- **Remove Single Product from Cart**: Individual product removal
- **Remove Multiple Products from Cart**: Bulk product removal
- **Final Logout**: Complete session termination

## Quick Start

### Prerequisites
- Python 3.8 or higher
- Visual Studio Build Tools (for Windows)
- Git
- OpenRouter API Key (for AI-powered features - optional)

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

4. **Configure OpenRouter API (Optional but Recommended)**
   Create a `.env` file in the project root:
   ```bash
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENROUTER_MODEL=openai/gpt-3.5-turbo
   ```

### Using the Agentic Pipeline

#### Option 1: Streamlit Web UI (Recommended)
```bash
streamlit run ui/streamlit_app.py
```
Then open http://localhost:8501 in your browser to:
- Generate test cases and scripts from feature descriptions
- Run existing tests
- View execution history
- Check memory statistics

#### Option 2: CLI Interface
```bash
# Generate test cases and scripts
python main.py generate "Login functionality"

# Generate without running tests
python main.py generate "Shopping cart" --no-run

# Run existing tests
python main.py run

# View execution history
python main.py history --latest

# Check memory statistics
python main.py memory

# Clear memory
python main.py clear --confirm
```

### Running Tests

#### Option 1: Run Original Test Script
```bash
python test_saucedemo.py
```

#### Option 2: Run Traditional Test Suites
```bash
# Run all tests
pytest tests/playwright/ -v

# Run specific test suites
pytest tests/playwright/test_login.py -v
pytest tests/playwright/test_shopping_cart.py -v
pytest tests/playwright/test_logout.py -v
```

#### Option 3: Run Generated Test Suites
```bash
# Run all generated tests
pytest tests/playwright/test_add_single_product_to_cart.py -v
pytest tests/playwright/test_add_multiple_products_to_cart.py -v
pytest tests/playwright/test_remove_single_product_from_cart.py -v
pytest tests/playwright/test_remove_multiple_products_from_cart.py -v
pytest tests/playwright/test_final_logout.py -v
```

#### Option 4: Run with Different Browsers
```bash
# Firefox
pytest tests/playwright/ -v --browser firefox

# WebKit
pytest tests/playwright/ -v --browser webkit

# Headed mode (visible browser)
pytest tests/playwright/ -v --headed
```

## Test Execution Results

### Expected Output
All tests should pass and display:
```
=== X passed in XX.XXXs ===
```
(where X is the total number of test scenarios)

### Test Coverage
- **Traditional Tests**: 15 test scenarios
  - Login Tests: 6 scenarios (standard user, locked out user, invalid credentials, problem user, empty credentials, special characters)
  - Shopping Cart Tests: 5 scenarios  
  - Logout Tests: 2 scenarios (successful logout, logout after adding to cart)
- **Generated Tests**: 30+ test scenarios
  - Login: 4 scenarios
  - Add Single Product to Cart: 5 scenarios
  - Add Multiple Products to Cart: 1 scenario
  - Remove Single Product from Cart: 5 scenarios
  - Remove Multiple Products from Cart: 6 scenarios
  - Final Logout: 5 scenarios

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
# OpenRouter API Configuration (for AI-powered features)
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=openai/gpt-3.5-turbo

# Jira Integration (for fetching user stories and creating tickets)
JIRA_URL=https://your-domain.atlassian.net/
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your-jira-api-token

# Optional: Set base URL
export BASE_URL=https://www.saucedemo.com

# Optional: Set browser
export BROWSER=chromium
```

### VS Code Configuration
The project includes `.vscode/settings.json` to automatically load environment variables from `.env` file in terminals. This enables the OpenRouter API key to be used without manual configuration.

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

### Completed Features (As of Current Version)
✅ AI-powered test generation using OpenRouter API
✅ Tool-calling architecture with persistent memory
✅ CLI interface for pipeline operations
✅ Streamlit web UI with modern interface
✅ Complete test coverage for all SauceDemo features
✅ Human-readable dropdown labels for test selection
✅ VS Code integration for environment variables
✅ Jira integration for fetching user stories with ADF to plain text conversion
✅ Proper filename sanitization for generated files
✅ State management fixes for Jira user story fetching
✅ Result display logic for Jira case in Streamlit UI

### Planned Features
1. **Parallel Test Execution** - Run multiple tests concurrently
2. **Advanced Reporting** - Enhanced Allure report generation
3. **Screenshot Capture** - Automatic screenshots on test failure
4. **API Testing Integration** - REST API test coverage
5. **Mobile Testing Support** - Mobile browser compatibility
6. **Test Data Management** - External test data sources
7. **CI/CD Integration** - Jenkins, GitHub Actions, Azure DevOps pipelines
8. **Performance Testing** - Load and stress testing capabilities

## Contributing

### Adding New Tests

#### Traditional Method
1. Create feature file in `features/`
2. Implement page objects in `page_objects.py`
3. Add test methods in appropriate test file
4. Update coverage analysis

#### Using Agentic Pipeline (Recommended)
1. Use Streamlit UI or CLI to generate tests:
   ```bash
   python main.py generate "Your feature description"
   ```
2. Review generated Gherkin test cases and Playwright scripts
3. Run tests to validate functionality
4. Make manual adjustments if needed

### Code Standards
- Follow PEP 8 for Python code
- Use descriptive variable names
- Add comprehensive logging
- Include docstrings for methods
- Use tool-calling pattern for new features

## Dependencies

### Traditional Test Automation
- **playwright==1.44.0**: Browser automation framework
- **pytest==8.2.2**: Test runner framework
- **pytest-playwright==0.5.2**: Playwright pytest integration

### AI-Powered Agentic Pipeline
- **openai==1.12.0**: OpenAI API client (used with OpenRouter)
- **python-dotenv==1.0.0**: Environment variable management
- **allure-pytest==2.13.2**: Allure reporting integration
- **streamlit==1.31.0**: Web UI framework

## OpenRouter API Configuration

### AI-Powered Features
The agentic pipeline uses OpenRouter API for intelligent test generation and coverage analysis.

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

### Fallback Behavior
If the API key is not configured or the API is unavailable, the system uses fallback templates to ensure the pipeline continues to work without AI-generated content.

### VS Code Integration
The project includes `.vscode/settings.json` to automatically load environment variables from `.env` file in VS Code terminals. This enables the OpenRouter API key to be used without manual configuration.

## Support

### Documentation
- Playwright Documentation: https://playwright.dev/python/
- pytest Documentation: https://docs.pytest.org/
- SauceDemo Site: https://www.saucedemo.com/

### Contact
For issues or questions regarding this test automation framework, please refer to the project documentation or create an issue in the project repository.

---

**Note**: This project is for demonstration and educational purposes. The test automation framework can be adapted for other e-commerce applications with similar functionality.
