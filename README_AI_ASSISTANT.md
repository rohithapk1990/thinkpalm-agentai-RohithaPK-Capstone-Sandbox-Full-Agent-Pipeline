# AI-Powered Test Automation Assistant

## Overview

A modern, React-based web application that integrates with OpenRouter.ai to generate comprehensive test automation assets for SauceDemo using multiple AI models.

## Features

### Core Functionality
- **Module Selection**: Choose from Login, Add to Cart, Remove from Cart, Logout, or All Modules
- **AI Model Selection**: Support for Mistral 7B, LLaMA 3 8B, and Gemma 7B IT
- **Dynamic Generation**: 
  - Gherkin BDD test cases
  - Playwright Python scripts
  - Coverage gap analysis

### UI Components
- **Modern Design**: Clean, responsive interface using Tailwind CSS
- **Tabbed Output**: Organized display of generated content
- **Copy Functionality**: Easy copying of generated code
- **Loading Indicators**: Visual feedback during API calls
- **Error Handling**: Comprehensive error messages

## Quick Start

### 1. Open the Application
Open `index.html` in your web browser:
```bash
# Option 1: Double-click the file
# Option 2: Use Python's built-in server
python -m http.server 8000
# Then visit http://localhost:8000/index.html
```

### 2. Get OpenRouter API Key
1. Visit [OpenRouter.ai](https://openrouter.ai/)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key for use in the application

### 3. Configure and Generate
1. **Select Module**: Choose from dropdown
2. **Enter API Key**: Paste your OpenRouter API key
3. **Choose AI Model**: Select preferred model
4. **Feature Description**: Use default or customize
5. **Generate**: Click any generation button

## Architecture

### Component Structure
```
App (Main Component)
  |- Dropdown (Module & Model Selection)
  |- InputField (API Key with show/hide)
  |- TextArea (Feature Description)
  |- Button (Generate actions)
  |- OutputPanel (Tabbed display)
```

### Service Layer
- **openRouterService**: Handles API communication
- **Dynamic Prompt Generation**: Module-specific prompts
- **Error Handling**: Comprehensive error management

### State Management
- React hooks for state management
- Loading states for each generation type
- Error state for user feedback
- Tab management for output display

## API Integration

### OpenRouter API Configuration
```javascript
const response = await fetch('https://openrouter.ai/api/v1/chat/completions', {
    method: 'POST',
    headers: {
        'Authorization': `Bearer ${apiKey}`,
        'Content-Type': 'application/json',
        'HTTP-Referer': window.location.origin,
        'X-Title': 'AI Test Automation Assistant'
    },
    body: JSON.stringify({
        model: model,
        messages: [{ role: 'user', content: prompt }],
        max_tokens: 2000,
        temperature: 0.7
    })
});
```

### Dynamic Prompt Generation
Prompts are generated based on:
- **Generation Type** (gherkin/playwright/coverage)
- **Selected Module** (login/cart/remove/logout/all)
- **Feature Description** (user input)

## Generated Outputs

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

### Playwright Python Scripts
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

### Coverage Reports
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

## Module-Specific Logic

### Login Module
- Authentication scenarios
- Valid/invalid credentials
- Error handling
- Session management

### Add to Cart Module
- Multiple product addition
- Cart validation
- State management
- Product selection

### Remove from Cart Module
- Product removal
- Cart updates
- Empty cart scenarios
- State validation

### Logout Module
- Session termination
- Multi-page logout
- Session cleanup

### All Modules
- Complete E2E flow
- Integration testing
- Full user journey

## Technical Implementation

### Frontend Stack
- **React 18**: Component-based architecture
- **Tailwind CSS**: Utility-first styling
- **Babel Standalone**: In-browser JSX transformation

### Key Features
- **Responsive Design**: Works on all screen sizes
- **Loading States**: Visual feedback for API calls
- **Copy Functionality**: One-click copy to clipboard
- **Error Handling**: User-friendly error messages
- **Tab Navigation**: Organized output display

### Security
- **API Key Protection**: Password field with show/hide toggle
- **Client-side Validation**: Input validation before API calls
- **Error Sanitization**: Safe error message display

## Usage Examples

### Example 1: Login Module Testing
1. Select "Login" from module dropdown
2. Enter OpenRouter API key
3. Click "Generate Testcases (Gherkin)"
4. Review generated BDD scenarios
5. Switch to "Playwright Code" tab
6. Click "Generate Playwright Script"
7. Copy generated code for use

### Example 2: Complete Flow Testing
1. Select "All Modules" from dropdown
2. Use default feature description
3. Click "Generate Playwright Script"
4. Review comprehensive E2E test
5. Click "Report Coverage Gap" for analysis

## Troubleshooting

### Common Issues

1. **API Key Error**
   - Ensure valid OpenRouter API key
   - Check account credits
   - Verify key format

2. **Generation Timeout**
   - Check internet connection
   - Try different AI model
   - Reduce feature description length

3. **Output Quality**
   - Try different AI models
   - Customize feature description
   - Use specific module selection

4. **Copy Functionality**
   - Ensure browser supports clipboard API
   - Check browser permissions
   - Try manual selection and copy

### Error Messages
- "Please enter your OpenRouter API key" - API key required
- "Please provide a feature description" - Description required
- "HTTP error! status: 401" - Invalid API key
- "HTTP error! status: 429" - Rate limit exceeded

## Best Practices

### For Optimal Results
1. **Use Specific Modules**: Better results with focused modules
2. **Clear Descriptions**: Detailed feature descriptions
3. **Model Selection**: Choose appropriate AI model
4. **Iterate**: Generate, review, and refine

### For Integration
1. **Test Generated Code**: Validate before production use
2. **Customize Selectors**: Adjust for your application
3. **Add Assertions**: Enhance test coverage
4. **Error Handling**: Add robust error management

## Model Selection Guide

### Mistral 7B Instruct
- **Pros**: Fast, cost-effective
- **Best for**: Basic scenarios, quick generation
- **Recommended**: Free tier users

### LLaMA 3 8B Instruct
- **Pros**: Better logic, comprehensive output
- **Best for**: Complex scenarios, detailed scripts
- **Recommended**: Quality-focused users

### Gemma 7B IT
- **Pros**: Structured output, good formatting
- **Best for**: Well-formatted code and reports
- **Recommended**: Documentation needs

## Future Enhancements

### Planned Features
- **Additional AI Models**: Claude, GPT variants
- **Test Execution**: Run generated tests directly
- **Export Options**: Download generated files
- **History**: Previous generations tracking
- **Templates**: Pre-defined feature templates

### Integration Possibilities
- **CI/CD Integration**: GitHub Actions, Jenkins
- **Test Management**: TestRail, Jira integration
- **Version Control**: Git integration for test files
- **Collaboration**: Team sharing features

## Support and Resources

### Documentation
- **OpenRouter API**: https://openrouter.ai/docs
- **React Documentation**: https://react.dev/
- **Tailwind CSS**: https://tailwindcss.com/docs
- **Playwright**: https://playwright.dev/

### Community
- **OpenRouter Discord**: Community support
- **React Community**: Help and discussions
- **Testing Communities**: Best practices and tips

---

**Note**: This application requires an active OpenRouter API key and internet connection. Generated code should be reviewed and tested before production use.
