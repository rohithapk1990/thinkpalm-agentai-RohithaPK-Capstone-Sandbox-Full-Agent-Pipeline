"""
TestCaseAgent - AI Agent for generating Gherkin test cases from feature descriptions
Uses OpenAI/OpenRouter API for intelligent test case generation
"""
import os
import logging
from typing import Optional
from openai import OpenAI

logger = logging.getLogger(__name__)


class TestCaseAgent:
    """Agent for generating Gherkin test cases from feature descriptions"""
    
    def __init__(self, api_key: str = None, model: str = None):
        """
        Initialize TestCaseAgent with OpenAI/OpenRouter API
        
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
        
        logger.info(f"TestCaseAgent initialized with model: {self.model}")
    
    def generate(self, feature_description: str, existing_features: list = None) -> str:
        """
        Generate Gherkin test cases from feature description
        
        Args:
            feature_description: Description of the feature to test
            existing_features: List of existing feature files (to avoid duplication)
        
        Returns:
            Generated Gherkin feature file content
        """
        try:
            # Build prompt
            prompt = self._build_prompt(feature_description, existing_features)
            
            logger.info(f"Generating test cases for feature: {feature_description}")
            
            # Call AI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert QA automation engineer specializing in BDD/Gherkin test cases for web applications. Generate comprehensive, well-structured Gherkin feature files with multiple scenarios covering positive, negative, and edge cases."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=2000,
                temperature=0.7
            )
            
            gherkin_content = response.choices[0].message.content.strip()
            
            logger.info("Successfully generated Gherkin test cases")
            return gherkin_content
            
        except Exception as e:
            logger.error(f"Failed to generate test cases: {str(e)}")
            # Return fallback template
            return self._generate_fallback(feature_description)
    
    def _build_prompt(self, feature_description: str, existing_features: list = None) -> str:
        """Build prompt for AI generation"""
        prompt = f"""
Generate a comprehensive Gherkin feature file for the following feature description:

Feature: {feature_description}

Context: This is for SauceDemo e-commerce application (https://www.saucedemo.com/).
The application has:
- Login functionality with different user types (standard_user, locked_out_user, problem_user)
- Product inventory page with add to cart functionality
- Shopping cart with remove items
- Checkout process
- Logout functionality

Requirements:
1. Generate a Feature block with a clear feature name
2. Include 4-6 comprehensive scenarios covering:
   - Happy path / positive scenarios
   - Negative scenarios (error handling)
   - Edge cases
   - Boundary conditions
3. Use proper Gherkin syntax (Given, When, Then, And)
4. Include specific test data where applicable
5. Make scenarios realistic and actionable for test automation
"""
        
        if existing_features:
            prompt += f"\n\nExisting features to avoid duplicating: {', '.join(existing_features)}"
        
        return prompt
    
    def _generate_fallback(self, feature_description: str) -> str:
        """Generate fallback Gherkin content if AI fails"""
        feature_name = feature_description.replace(" ", "_").lower()
        
        fallback = f"""Feature: {feature_description}

  Scenario: Basic functionality
    Given I am on the SauceDemo application
    When I perform the action related to {feature_description}
    Then I should see the expected result

  Scenario: Error handling
    Given I am on the SauceDemo application
    When I perform an invalid action related to {feature_description}
    Then I should see an appropriate error message
"""
        return fallback
    
    def validate_gherkin(self, gherkin_content: str) -> dict:
        """
        Validate generated Gherkin content
        
        Args:
            gherkin_content: Gherkin content to validate
        
        Returns:
            Dictionary with validation results
        """
        validation = {
            "valid": True,
            "errors": [],
            "warnings": []
        }
        
        try:
            # Check for Feature keyword
            if "Feature:" not in gherkin_content:
                validation["valid"] = False
                validation["errors"].append("Missing Feature: keyword")
            
            # Check for Scenario keywords
            if "Scenario:" not in gherkin_content:
                validation["valid"] = False
                validation["errors"].append("Missing Scenario: keyword")
            
            # Check for Gherkin steps
            if not any(keyword in gherkin_content for keyword in ["Given", "When", "Then"]):
                validation["valid"] = False
                validation["errors"].append("Missing Gherkin step keywords (Given/When/Then)")
            
            # Check for multiple scenarios
            scenario_count = gherkin_content.count("Scenario:")
            if scenario_count < 2:
                validation["warnings"].append(f"Only {scenario_count} scenario(s) found. Consider adding more scenarios for better coverage.")
            
        except Exception as e:
            validation["valid"] = False
            validation["errors"].append(f"Validation error: {str(e)}")
        
        return validation
