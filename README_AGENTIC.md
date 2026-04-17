# AI-Powered Agentic QA Automation Pipeline

A complete end-to-end AI-powered test automation system that uses multiple AI agents to generate Gherkin test cases, Playwright scripts, and analyze coverage gaps automatically.

## 🎯 Overview

This system extends the existing SauceDemo Playwright project with an intelligent agentic pipeline that:

- **Generates Gherkin test cases** from feature descriptions using AI
- **Creates Playwright Python scripts** from Gherkin scenarios using AI
- **Executes tests** automatically using pytest
- **Analyzes coverage gaps** and suggests missing scenarios
- **Stores all results** in persistent memory
- **Provides a CLI interface** for easy interaction

## 🏗️ Architecture

```
User Input
    ↓
TestCaseAgent (AI) → Gherkin Test Cases
    ↓
ScriptAgent (AI) → Playwright Scripts
    ↓
FileTool → Save Files
    ↓
TestRunnerTool → Execute Tests
    ↓
JiraTool → Create Tickets (if failures)
    ↓
AnalysisAgent (AI) → Coverage Analysis
    ↓
MemoryTool → Store Results
    ↓
ReportTool → Generate Reports
```

## 📁 Project Structure

```
Suacedemo/
├── agents/                    # AI Agents
│   ├── __init__.py
│   ├── testcase_agent.py     # Generates Gherkin test cases
│   ├── script_agent.py       # Generates Playwright scripts
│   └── analysis_agent.py     # Analyzes coverage gaps
│
├── tools/                     # Tools for pipeline operations
│   ├── __init__.py
│   ├── memory_tool.py        # Persistent memory storage
│   ├── file_tool.py          # File operations
│   ├── test_runner_tool.py   # Test execution
│   ├── report_tool.py        # Report generation
│   └── jira_tool.py         # Jira integration
│
├── orchestrator/              # Pipeline coordination
│   ├── __init__.py
│   └── pipeline.py           # Main pipeline orchestrator
│
├── ui/                        # User interfaces
│   ├── __init__.py
│   └── cli.py                # Command-line interface
│
├── memory/                    # Persistent storage
│   └── memory.json           # Memory database
│
├── features/                  # Gherkin feature files (existing)
├── tests/playwright/          # Playwright test scripts (existing)
├── main.py                    # Entry point
└── requirements.txt           # Python dependencies
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure OpenRouter API Key

Create or update the `.env` file in the project root:

```bash
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=openai/gpt-3.5-turbo
```

**Note:** If you don't have an API key, the system will use fallback templates and still work (without AI-generated content).

### 3. Configure Jira Integration (Optional)

To enable automatic Jira ticket creation for test failures, add the following to your `.env` file:

```bash
JIRA_URL=https://your-domain.atlassian.net
JIRA_EMAIL=your_email@example.com
JIRA_API_TOKEN=your_jira_api_token
JIRA_PROJECT_KEY=TEST
```

**Note:** If Jira credentials are not configured, the system will use mock mode and log the actions it would take without actually creating tickets.

### 4. Run the Pipeline

```bash
# Generate test cases and scripts for a feature
python main.py generate "Login functionality"

# Generate without running tests
python main.py generate "Shopping cart" --no-run

# Generate without saving files
python main.py generate "Checkout process" --no-save

# Run existing tests
python main.py run

# Run specific test file
python main.py run --test-file test_login.py
```

## 📋 CLI Commands

### `generate` - Generate Test Cases and Scripts

```bash
python main.py generate <feature_description> [options]

Options:
  --no-run        Skip test execution
  --no-save       Skip saving generated files
  --feature-file  Custom feature filename
  --script-file   Custom script filename
  --output        Save output to file
```

**Example:**
```bash
python main.py generate "User registration with email verification" --output results.txt
```

### `run` - Run Existing Tests

```bash
python main.py run [options]

Options:
  --test-file    Specific test file to run
```

**Example:**
```bash
python main.py run --test-file test_shopping_cart.py
```

### `history` - Show Execution History

```bash
python main.py history [options]

Options:
  --latest       Show only the latest run
```

**Example:**
```bash
python main.py history --latest
```

### `memory` - Show Memory Statistics

```bash
python main.py memory
```

### `clear` - Clear Memory

```bash
python main.py clear --confirm
```

## 🔧 Components

### Agents

#### TestCaseAgent
- **Input:** Feature description
- **Output:** Gherkin feature file with multiple scenarios
- **AI Model:** OpenAI GPT-3.5-turbo via OpenRouter
- **Fallback:** Basic template if API unavailable

#### ScriptAgent
- **Input:** Gherkin scenarios
- **Output:** Playwright Python test scripts
- **AI Model:** OpenAI GPT-3.5-turbo via OpenRouter
- **Features:** Page Object Model, pytest fixtures, error handling

#### AnalysisAgent
- **Input:** Feature, test cases, test results
- **Output:** Coverage gap analysis
- **AI Model:** OpenAI GPT-3.5-turbo via OpenRouter
- **Output:** Prioritized recommendations, security gaps, performance gaps

### Tools

#### MemoryTool
- Persistent JSON-based storage
- Stores: feature, test_cases, scripts, execution_result, coverage_analysis
- Methods: store, retrieve, retrieve_latest, retrieve_all, update

#### FileTool
- Save feature files to `features/` directory
- Save test scripts to `tests/playwright/` directory
- Read existing files
- List available files

#### TestRunnerTool
- Execute pytest tests
- Support for specific test files
- Parse test statistics
- Return structured results

#### ReportTool
- Generate HTML reports
- Generate text summaries
- Generate Allure reports (if configured)
- Open reports in browser

#### JiraTool
- Create Jira tickets for test failures
- Update ticket status
- Add comments with test results
- Search for existing tickets using JQL
- Fetch user stories from Jira issues for test case generation
- Mock mode for development without Jira credentials

### Orchestrator

#### PipelineOrchestrator
- Coordinates all agents and tools
- Executes pipeline in sequence
- Error handling at each step
- Result aggregation and reporting

## 📊 Pipeline Flow

1. **Input:** Feature description
2. **Step 1:** TestCaseAgent generates Gherkin test cases
3. **Step 2:** ScriptAgent generates Playwright scripts
4. **Step 3:** FileTool saves generated files
5. **Step 4:** TestRunnerTool executes tests
6. **Step 5:** JiraTool creates tickets for test failures (if configured)
7. **Step 6:** AnalysisAgent analyzes coverage gaps
8. **Step 7:** MemoryTool stores all results
9. **Step 8:** ReportTool generates reports
9. **Output:** Complete test suite with coverage analysis

## 🔐 Configuration

### Environment Variables

```bash
# OpenRouter API Configuration
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=openai/gpt-3.5-turbo

# Jira Integration (Optional)
JIRA_URL=https://your-domain.atlassian.net
JIRA_EMAIL=your_email@example.com
JIRA_API_TOKEN=your_jira_api_token
JIRA_PROJECT_KEY=TEST

# Optional: Custom paths
BASE_URL=https://www.saucedemo.com
BROWSER=chromium
```

### Memory Configuration

Memory is stored in JSON format at `memory/memory.json`. Each run includes:

```json
{
  "run_id": "run_20260415_150437",
  "timestamp": "2026-04-15T15:04:37.542574",
  "feature": "Login functionality",
  "test_cases": "...",
  "scripts": "...",
  "execution_result": "...",
  "coverage_analysis": "..."
}
```

## 🎨 Example Usage

### Basic Workflow

```bash
# 1. Generate tests for a new feature
python main.py generate "Product search and filtering"

# 2. View the results
python main.py history --latest

# 3. Run the generated tests
python main.py run

# 4. Check memory statistics
python main.py memory
```

### Advanced Workflow

```bash
# Generate without running (for review)
python main.py generate "User profile management" --no-run --save my_feature.txt

# After review, run tests
python main.py run --test-file test_user_profile_management.py

# View detailed history
python main.py history
```

## 🔍 Integration with Existing Project

The agentic system integrates seamlessly with your existing SauceDemo project:

- **Reuses existing page objects:** `tests/playwright/page_objects.py`
- **Extends existing tests:** Adds new test files alongside existing ones
- **Compatible with existing features:** Works with `features/` directory
- **No breaking changes:** Existing tests continue to work

## 📈 Benefits

1. **Automated Test Generation:** No manual writing of test cases
2. **AI-Powered:** Intelligent test scenario generation
3. **Coverage Analysis:** Identifies gaps automatically
4. **Persistent Memory:** Track all test generations
5. **Easy CLI:** Simple command-line interface
6. **Extensible:** Add new agents and tools easily
7. **Fallback Support:** Works even without API keys

## 🛠️ Troubleshooting

### API Key Issues

If you see `401 Unauthorized` errors:
- Check your `.env` file has the correct `OPENROUTER_API_KEY`
- Verify your API key is valid at OpenRouter
- The system will use fallback templates if API is unavailable

### Test Execution Failures

If tests fail:
- Check that Playwright browsers are installed: `playwright install`
- Verify page objects are correct in `tests/playwright/page_objects.py`
- Check the SauceDemo site is accessible

### Memory Issues

If memory has issues:
- Clear memory: `python main.py clear --confirm`
- Check `memory/memory.json` file permissions
- Verify disk space is available

## 📝 Requirements

- Python 3.8+
- Playwright browsers
- OpenRouter API key (optional, for AI features)
- Existing SauceDemo project structure

## 🚧 Future Enhancements

- [ ] Streamlit UI for web interface
- [ ] Support for more AI models
- [ ] Parallel test execution
- [ ] Integration with CI/CD
- [ ] Test data management
- [ ] API testing support
- [ ] Mobile testing support

## 📄 License

This project extends the existing SauceDemo test automation framework.
