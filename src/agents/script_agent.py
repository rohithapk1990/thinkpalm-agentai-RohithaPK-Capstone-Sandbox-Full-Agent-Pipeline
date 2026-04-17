"""
ScriptAgent - AI Agent for generating Playwright Python scripts from Gherkin scenarios
Uses OpenAI/OpenRouter API for intelligent script generation
"""
import os
import logging
from typing import Optional
from openai import OpenAI

logger = logging.getLogger(__name__)


class ScriptAgent:
    """Agent for generating Playwright Python scripts from Gherkin scenarios"""
    
    def __init__(self, api_key: str = None, model: str = None):
        """
        Initialize ScriptAgent with OpenAI/OpenRouter API
        
        Args:
            api_key: OpenRouter API key (if None, reads from OPENROUTER_API_KEY env var)
            model: Model to use (if None, reads from OPENROUTER_MODEL env var or uses default)
        """
        # Load environment variables
        from dotenv import load_dotenv
        load_dotenv()
        
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        self.model = model or os.getenv("OPENROUTER_MODEL", "openai/gpt-3.5-turbo")
        
        if not self.api_key:
            logger.warning("No API key provided. Set OPENROUTER_API_KEY environment variable.")
        
        # Initialize OpenAI client
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://openrouter.ai/api/v1"
        )
        
        logger.info(f"ScriptAgent initialized with model: {self.model}")
    
    def generate(self, gherkin_content: str, existing_page_objects: str = None) -> str:
        """
        Generate Playwright Python script from Gherkin scenarios
        
        Args:
            gherkin_content: Gherkin feature file content
            existing_page_objects: Existing page objects code (for reference)
        
        Returns:
            Generated Playwright Python test script
        """
        try:
            # Build prompt
            prompt = self._build_prompt(gherkin_content, existing_page_objects)
            
            logger.info("Generating Playwright scripts from Gherkin scenarios")
            
            # Call AI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert test automation engineer specializing in Playwright with Python. Generate clean, well-structured Python test scripts using Page Object Model. The scripts should follow pytest conventions and include proper fixtures, error handling, and logging."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=3000,
                temperature=0.7
            )
            
            script_content = response.choices[0].message.content.strip()
            
            logger.info("Successfully generated Playwright scripts")
            return script_content
            
        except Exception as e:
            logger.error(f"Failed to generate scripts: {str(e)}")
            # Return fallback template
            return self._generate_fallback(gherkin_content)
    
    def _build_prompt(self, gherkin_content: str, existing_page_objects: str = None) -> str:
        """Build prompt for AI generation"""
        prompt = f"""
Generate a comprehensive Playwright Python test script for the following Gherkin feature:

{gherkin_content}

Context:
- This is for SauceDemo e-commerce application (https://www.saucedemo.com/)
- Use Page Object Model pattern
- Follow pytest conventions
- Use the existing page objects structure

Existing Page Objects Reference:
{existing_page_objects if existing_page_objects else "Use standard Page Object Model with LoginPage, InventoryPage, CartPage classes"}

Requirements:
1. Create a test class with descriptive name (e.g., TestLogin, TestShoppingCart)
2. Include pytest fixtures for browser setup and teardown
3. Implement each scenario as a separate test method
4. Use proper assertions and error handling
5. Add logging statements for key actions
6. Follow the existing page object structure
7. Import necessary modules (logging, pytest, playwright.sync_api)
8. Use headless=False for visibility during development
9. Include if __name__ == '__main__': pytest.main([__file__, '-v']) at the end

The script should be immediately runnable with pytest.
"""
        return prompt
    
    def _generate_fallback(self, gherkin_content: str) -> str:
        """Generate fallback script content if AI fails"""
        fallback = '''"""
Test Suite for SauceDemo Feature
"""
import logging
import pytest
from playwright.sync_api import sync_playwright
from page_objects import LoginPage, InventoryPage, CartPage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestFeature:
    """Test class for feature scenarios"""
    
    @pytest.fixture(scope="function")
    def page(self):
        """Fixture to provide page object"""
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            yield page
            browser.close()
    
    def test_scenario_1(self, page):
        """Test scenario 1"""
        # TODO: Implement test logic based on Gherkin scenarios
        logger.info("Executing test scenario 1")
        pass
    
    def test_scenario_2(self, page):
        """Test scenario 2"""
        # TODO: Implement test logic based on Gherkin scenarios
        logger.info("Executing test scenario 2")
        pass

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
'''
        return fallback
    
    def validate_script(self, script_content: str) -> dict:
        """
        Validate generated Playwright script
        
        Args:
            script_content: Python script content to validate
        
        Returns:
            Dictionary with validation results
        """
        validation = {
            "valid": True,
            "errors": [],
            "warnings": []
        }
        
        try:
            # Check for required imports
            required_imports = ["import pytest", "from playwright.sync_api"]
            for imp in required_imports:
                if imp not in script_content:
                    validation["warnings"].append(f"Missing import: {imp}")
            
            # Check for test class
            if "class Test" not in script_content:
                validation["valid"] = False
                validation["errors"].append("Missing test class (should start with 'class Test')")
            
            # Check for pytest fixture
            if "@pytest.fixture" not in script_content:
                validation["warnings"].append("Missing pytest fixture for browser setup")
            
            # Check for test methods
            if "def test_" not in script_content:
                validation["valid"] = False
                validation["errors"].append("No test methods found (should start with 'def test_')")
            
            # Check for page object usage
            if "LoginPage" not in script_content and "InventoryPage" not in script_content:
                validation["warnings"].append("Script may not be using Page Object Model")
            
        except Exception as e:
            validation["valid"] = False
            validation["errors"].append(f"Validation error: {str(e)}")
        
        return validation
