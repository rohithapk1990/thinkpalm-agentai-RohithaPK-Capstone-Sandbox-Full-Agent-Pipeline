# SauceDemo AI-Powered Test Automation Project

## Project Overview

This is a comprehensive AI-powered agentic pipeline for SauceDemo test automation that integrates traditional test automation with AI-generated test cases and scripts. The project includes:

- **Traditional Test Automation**: BDD/Gherkin test cases, Playwright automation scripts, coverage analysis
- **AI-Powered Agentic Pipeline**: Multi-agent architecture with tool-calling for automatic test generation
- **Multiple Interfaces**: CLI and Streamlit web UI for test generation and execution
- **Jira Integration**: Fetch user stories, create tickets for failures, update status

## Author Information

- **Name**: Rohitha PK
- **Track**: QA / Testing
- **Lab Name**: Capstone Sandbox — Full Agent Pipeline

## Tools and Technologies Used

### Test Automation Framework
- **Playwright** (v1.44.0): Browser automation framework for cross-browser testing
- **pytest** (v8.2.2): Test runner framework with fixtures and plugins
- **pytest-playwright** (v0.5.2): Playwright pytest integration

### AI and Machine Learning
- **OpenAI** (v1.12.0): OpenAI API client (used with OpenRouter for AI-powered features)
- **OpenRouter API**: AI model gateway for intelligent test generation and coverage analysis

### Web UI Framework
- **Streamlit** (v1.31.0): Modern web interface for test generation and execution

### Development Tools
- **python-dotenv** (v1.0.0): Environment variable management
- **allure-pytest** (v2.13.2): Allure reporting integration

### Project Management Integration
- **Jira API**: Integration for fetching user stories, creating tickets, and updating status
- **ADF Conversion**: Automatic Atlassian Document Format to plain text conversion

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Visual Studio Build Tools (for Windows - Playwright requirement)
- OpenRouter API Key (optional but recommended for AI features)
- Jira credentials (optional, for Jira integration)

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Install Playwright Browsers
```bash
playwright install
```

### 3. Configure Environment Variables (Optional but Recommended)

Create a `.env` file in the project root:

```bash
# OpenRouter API Configuration (for AI-powered features)
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=openai/gpt-3.5-turbo

# Jira Integration (for fetching user stories and creating tickets)
JIRA_URL=https://your-domain.atlassian.net/
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your-jira-api-token
```

## How to Run the Project

### Option 1: Streamlit Web UI (Recommended)

The Streamlit web interface provides a modern, user-friendly way to generate tests, run tests, and view results.

```bash
streamlit run src/ui/streamlit_app.py
```

Then open http://localhost:8501 in your browser to:
- Generate test cases and scripts from feature descriptions
- Fetch user stories from Jira with automatic ADF conversion
- Run existing tests
- View execution history
- Check memory statistics

### Option 2: CLI Interface

Use the command-line interface for quick operations:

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

### Option 3: Run Traditional Test Scripts

Run the original test script:

```bash
python test_saucedemo.py
```

### Option 4: Run pytest Test Suites

Run all traditional test suites:

```bash
# Run all tests
pytest src/tests/playwright/ -v

# Run specific test suites
pytest src/tests/playwright/test_login.py -v
pytest src/tests/playwright/test_shopping_cart.py -v
pytest src/tests/playwright/test_logout.py -v

# Run generated test suites
pytest src/tests/playwright/test_add_single_product_to_cart.py -v
pytest src/tests/playwright/test_add_multiple_products_to_cart.py -v
pytest src/tests/playwright/test_remove_single_product_from_cart.py -v
pytest src/tests/playwright/test_remove_multiple_products_from_cart.py -v
pytest src/tests/playwright/test_final_logout.py -v
```

### Option 5: Run with Different Browsers

```bash
# Firefox
pytest src/tests/playwright/ -v --browser firefox

# WebKit
pytest src/tests/playwright/ -v --browser webkit

# Headed mode (visible browser)
pytest src/tests/playwright/ -v --headed

# Slow motion for debugging
pytest src/tests/playwright/ -v --slowmo 1000
```

## Project Architecture

### AI Agents
- **TestCaseAgent**: Generates Gherkin test cases from feature descriptions using OpenRouter API
- **ScriptAgent**: Generates Playwright Python scripts from Gherkin scenarios
- **AnalysisAgent**: Analyzes test coverage gaps and provides recommendations

### Tool-Calling Architecture
- **MemoryTool**: Persistent JSON-based storage for all pipeline data
- **FileTool**: Saves feature files and test scripts to appropriate directories
- **TestRunnerTool**: Executes pytest tests and parses results
- **ReportTool**: Generates HTML, text, and Allure reports
- **JiraTool**: Jira integration for fetching user stories and creating tickets

### Pipeline Orchestration
- **Automated Workflow**: Feature description → Test cases → Scripts → Execution → Jira ticket creation → Analysis
- **Error Handling**: Graceful fallback templates when API unavailable
- **Memory Persistence**: Stores all runs with feature, test cases, scripts, and coverage analysis

## Test Coverage

### Traditional Tests
- **Login Tests**: 6 scenarios (standard user, locked out user, invalid credentials, problem user, empty credentials, special characters)
- **Shopping Cart Tests**: 5 scenarios
- **Logout Tests**: 2 scenarios (successful logout, logout after adding to cart)

### AI-Generated Tests
- **Login**: 4 scenarios
- **Add Single Product to Cart**: 5 scenarios
- **Add Multiple Products to Cart**: 1 scenario
- **Remove Single Product from Cart**: 5 scenarios
- **Remove Multiple Products from Cart**: 6 scenarios
- **Final Logout**: 5 scenarios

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

5. **OpenRouter API 401 Error**
   - Verify API key in `.env` file
   - Check API key validity at https://openrouter.ai/keys

### Debug Mode
Add breakpoints to debug:
```python
import pdb; pdb.set_trace()
```

### Logging
Tests automatically generate logs. Check console output for detailed information.

## Project Structure

```
Final project/
  README.md                 # This file
  README_PROJECT.md         # Detailed project documentation
  README_AGENTIC.md         # Agentic pipeline documentation
  requirements.txt          # Python dependencies
  main.py                   # Entry point for agentic pipeline
  test_saucedemo.py         # Original test script
  .env                      # Environment variables (API keys)
  .vscode/
    settings.json           # VS Code settings for .env file support

  src/
    features/               # BDD/Gherkin test cases
    tests/playwright/       # Playwright Python test scripts
    agents/                 # AI Agents for test generation
    tools/                  # Tool-calling architecture
    orchestrator/           # Pipeline coordination
    ui/                     # User interfaces (CLI and Streamlit)
    memory/                 # Persistent storage (memory.json)

  reports/                  # Test reports and analysis
  screenshots/              # Test execution screenshots
```

## Expected Results

All tests should pass and display:
```
=== X passed in XX.XXXs ===
```
(where X is the total number of test scenarios)

## Additional Documentation

- **README_PROJECT.md**: Comprehensive project documentation with detailed features and architecture
- **README_AGENTIC.md**: Detailed agentic pipeline documentation
- **README_AI_ASSISTANT.md**: AI assistant integration documentation
"# MiniProject" 
"# MinProject" 
"# thinkpalm-agentai-Rohitha-PK-Capstone-Sandbox-Full-Agent-Pipeline" 
"# thinkpalm-agentai-RohithaPK-Capstone-Sandbox-Full-Agent-Pipeline" 
