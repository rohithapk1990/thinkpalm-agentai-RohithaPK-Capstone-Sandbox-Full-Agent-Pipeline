# AI Test Automation Assistant - Setup Instructions

## Overview

The AI-Powered Test Automation Assistant is a web-based application that integrates with OpenRouter.ai to generate comprehensive test automation assets for SauceDemo using various AI models.

## Features

- **Module Selection**: Choose from Login, Add to Cart, Remove from Cart, Logout, or Complete Flow
- **AI Model Selection**: Support for Mistral, LLaMA, Gemma, and Claude models
- **OpenRouter Integration**: Uses your OpenRouter API key for AI generation
- **Multiple Outputs**: 
  - Gherkin test cases
  - Playwright Python scripts
  - Coverage gap analysis
- **Modern UI**: Responsive design with loading states and error handling

## Quick Start

### 1. Open the Application
Open `ai_test_assistant.html` in your web browser:
```bash
# Option 1: Double-click the file
# Option 2: Use Python's built-in server
python -m http.server 8000
# Then visit http://localhost:8000/ai_test_assistant.html
```

### 2. Get OpenRouter API Key
1. Visit [OpenRouter.ai](https://openrouter.ai/)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key for use in the application

### 3. Configure the Application
1. **Select Module**: Choose from the dropdown:
   - Login
   - Add Multiple Products to Cart
   - Remove Product from Cart
   - Logout
   - Complete Shopping Flow

2. **Enter API Token**: Paste your OpenRouter API key
3. **Choose AI Model**: Select from available models:
   - Mistral 7B Instruct (Recommended for free tier)
   - LLaMA 3 8B Instruct
   - Gemma 7B IT
   - Claude 3 Haiku

4. **Feature Description**: The app auto-populates sample descriptions, or you can customize

### 4. Generate Test Assets

#### Option 1: Generate Individual Assets
- **Generate Test Cases**: Creates BDD/Gherkin test scenarios
- **Generate Playwright Script**: Creates Python Playwright automation code
- **Report Coverage Gap**: Analyzes testing gaps and recommendations

#### Option 2: Generate All
- Click **Generate All** to create all three assets simultaneously

## Usage Examples

### Example 1: Login Module
1. Select "Login" from module dropdown
2. Enter your OpenRouter API key
3. Choose "Mistral 7B Instruct" model
4. Click "Generate Test Cases"
5. Review generated Gherkin scenarios
6. Click "Generate Playwright Script" for automation code
7. Click "Report Coverage Gap" for analysis

### Example 2: Complete Flow
1. Select "Complete Shopping Flow"
2. Use auto-populated feature description
3. Click "Generate All"
4. Get comprehensive test assets for end-to-end testing

## Generated Output Formats

### Gherkin Test Cases
```gherkin
Feature: SauceDemo Login Functionality

  Scenario: Successful login with valid credentials
    Given I am on the SauceDemo login page
    When I enter username "standard_user" in the username field
    And I enter password "secret_sauce" in the password field
    And I click the login button
    Then I should be redirected to the inventory page
```

### Playwright Python Script
```python
import pytest
from playwright.sync_api import sync_playwright

class TestLogin:
    def test_successful_login(self):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            
            page.goto("https://www.saucedemo.com")
            page.fill("#user-name", "standard_user")
            page.fill("#password", "secret_sauce")
            page.click("#login-button")
            
            assert page.locator(".inventory_list").is_visible()
            browser.close()
```

### Coverage Report
```
# Coverage Analysis Report

## Current Coverage
- Login scenarios: 85%
- Error handling: 60%
- Edge cases: 40%

## Coverage Gaps
1. Performance testing
2. Security testing
3. Accessibility testing
```

## Troubleshooting

### Common Issues

1. **API Token Error**
   - Ensure your OpenRouter API key is valid
   - Check if you have credits in your OpenRouter account
   - Verify the token doesn't have extra spaces

2. **Module Selection Error**
   - Make sure to select a module before generating
   - Feature description will auto-populate after module selection

3. **Generation Timeout**
   - Some models may take longer to respond
   - Try switching to a faster model (Mistral 7B)
   - Check your internet connection

4. **Output Quality Issues**
   - Try different AI models for better results
   - Customize the feature description for more specific outputs
   - Use the "Generate All" button for consistent results

### Error Messages

- **"OpenRouter API token is required"**: Enter your API key in the token field
- **"Please select a module and provide feature description"**: Choose a module from dropdown
- **"HTTP error! status: 401"**: Your API key is invalid or expired
- **"HTTP error! status: 429"**: Rate limit reached, try again later

## Advanced Features

### Custom Feature Descriptions
While the app provides sample descriptions, you can customize them for more specific results:

```
Example Custom Description:
"As a premium user, I want to login using biometric authentication,
add items to wishlist, apply discount codes, and checkout with PayPal."
```

### Model Selection Guide
- **Mistral 7B Instruct**: Fast, good for basic scenarios
- **LLaMA 3 8B Instruct**: Better for complex logic
- **Gemma 7B IT**: Good for structured outputs
- **Claude 3 Haiku**: Best for comprehensive analysis

### API Usage Tips
- Free tier has rate limits
- Monitor your OpenRouter usage
- Different models have different costs
- Mistral 7B is most cost-effective for free tier

## Integration with Existing Tests

The generated Playwright scripts can be integrated with your existing test suite:

1. **Copy the generated code** to your test files
2. **Install dependencies**: `pip install playwright pytest`
3. **Run tests**: `pytest your_test_file.py -v`
4. **Customize** selectors and assertions as needed

## Best Practices

1. **Start with Complete Flow**: Use the complete flow module for comprehensive testing
2. **Iterate**: Generate, review, and refine outputs
3. **Combine**: Use individual generation for focused improvements
4. **Validate**: Always test generated scripts before production use
5. **Customize**: Modify generated code to fit your specific needs

## Support

### OpenRouter Support
- Documentation: https://openrouter.ai/docs
- API Reference: https://openrouter.ai/docs/api
- Pricing: https://openrouter.ai/pricing

### SauceDemo Reference
- Website: https://www.saucedemo.com/
- Test Data: standard_user/secret_sauce

### Model Documentation
- Mistral: https://docs.mistral.ai/
- LLaMA: https://llama.meta.com/
- Gemma: https://ai.google.dev/gemma
- Claude: https://docs.anthropic.com/claude

---

**Note**: This application uses OpenRouter.ai API calls. Ensure you have proper API credits and follow OpenRouter's usage policies.
