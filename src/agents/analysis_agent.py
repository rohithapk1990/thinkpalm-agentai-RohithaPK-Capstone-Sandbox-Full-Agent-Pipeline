"""
AnalysisAgent - AI Agent for identifying coverage gaps and suggesting missing test scenarios
Uses OpenAI/OpenRouter API for intelligent coverage analysis
"""
import os
import logging
from typing import Optional, List
from openai import OpenAI

logger = logging.getLogger(__name__)


class AnalysisAgent:
    """Agent for analyzing test coverage and identifying gaps"""
    
    def __init__(self, api_key: str = None, model: str = None):
        """
        Initialize AnalysisAgent with OpenAI/OpenRouter API
        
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
        
        logger.info(f"AnalysisAgent initialized with model: {self.model}")
    
    def analyze_coverage(self, feature: str, test_cases: str, 
                         test_results: dict = None, existing_features: list = None) -> str:
        """
        Analyze test coverage and identify gaps
        
        Args:
            feature: Feature description
            test_cases: Generated Gherkin test cases
            test_results: Test execution results
            existing_features: List of existing feature files
        
        Returns:
            Coverage analysis report
        """
        try:
            # Build prompt
            prompt = self._build_prompt(feature, test_cases, test_results, existing_features)
            
            logger.info(f"Analyzing coverage for feature: {feature}")
            
            # Call AI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert QA analyst specializing in test coverage analysis. Identify gaps in test coverage, suggest missing scenarios, and provide actionable recommendations for improving test quality. Focus on functional, edge case, security, and performance testing aspects."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=2500,
                temperature=0.7
            )
            
            analysis_content = response.choices[0].message.content.strip()
            
            logger.info("Successfully generated coverage analysis")
            return analysis_content
            
        except Exception as e:
            logger.error(f"Failed to generate coverage analysis: {str(e)}")
            # Return fallback template
            return self._generate_fallback_analysis(feature)
    
    def _build_prompt(self, feature: str, test_cases: str, 
                      test_results: dict = None, existing_features: list = None) -> str:
        """Build prompt for AI generation"""
        prompt = f"""
Analyze the test coverage for the following feature:

Feature: {feature}

Generated Test Cases:
{test_cases}

Context:
- This is for SauceDemo e-commerce application (https://www.saucedemo.com/)
- The application includes login, product inventory, shopping cart, checkout, and logout functionality
"""
        
        if test_results:
            prompt += f"""
Test Execution Results:
- Success: {test_results.get('success', 'N/A')}
- Total Tests: {test_results.get('stats', {}).get('total', 'N/A')}
- Passed: {test_results.get('stats', {}).get('passed', 'N/A')}
- Failed: {test_results.get('stats', {}).get('failed', 'N/A')}
"""
        
        if existing_features:
            prompt += f"\nExisting Features: {', '.join(existing_features)}"
        
        prompt += """

Requirements:
Provide a comprehensive coverage analysis including:

1. **Coverage Assessment**:
   - What functionality is covered by the current tests?
   - What percentage of the feature is tested (estimate)?

2. **Identified Gaps**:
   - Missing functional scenarios
   - Edge cases not covered
   - Negative test scenarios missing
   - Boundary conditions not tested

3. **Security Testing Gaps**:
   - Input validation tests
   - Authentication/authorization tests
   - SQL injection/XSS considerations

4. **Performance Testing Gaps**:
   - Load testing scenarios
   - Response time validation
   - Concurrent user handling

5. **Recommendations**:
   - Priority (High/Medium/Low) for each gap
   - Specific test scenarios to add
   - Suggested test data variations

6. **Overall Quality Score**:
   - Rate current coverage (1-10)
   - Brief justification for the score

Format the output in a clear, structured manner with sections and bullet points.
"""
        return prompt
    
    def _generate_fallback_analysis(self, feature: str) -> str:
        """Generate fallback analysis if AI fails"""
        fallback = f"""
# Coverage Analysis for: {feature}

## Coverage Assessment
The generated test cases provide basic coverage for the feature. However, there are several areas that could be improved.

## Identified Gaps

### High Priority
- Additional edge case scenarios
- Error handling validation
- Boundary condition testing

### Medium Priority
- Integration with other features
- Data validation tests
- UI state verification

### Low Priority
- Performance testing scenarios
- Cross-browser compatibility
- Accessibility testing

## Security Testing Gaps
- Input validation tests
- Authentication edge cases
- Session management validation

## Performance Testing Gaps
- Load testing scenarios
- Response time validation
- Concurrent user handling

## Recommendations
1. Add more negative test scenarios
2. Include boundary value testing
3. Add error message validation
4. Consider integration test scenarios

## Overall Quality Score: 6/10
The current coverage provides a good foundation but needs expansion for comprehensive testing.
"""
        return fallback
    
    def suggest_missing_scenarios(self, feature: str, existing_scenarios: list) -> List[str]:
        """
        Suggest missing test scenarios based on feature description
        
        Args:
            feature: Feature description
            existing_scenarios: List of existing scenario names
        
        Returns:
            List of suggested missing scenarios
        """
        try:
            # Build prompt
            prompt = f"""
Based on the feature description below, suggest 5-10 additional test scenarios that are missing:

Feature: {feature}

Existing Scenarios:
{chr(10).join(f"- {s}" for s in existing_scenarios)}

Context: SauceDemo e-commerce application

Provide a list of missing scenarios covering:
- Edge cases
- Negative scenarios
- Security considerations
- Performance aspects
- Integration points
"""
            
            # Call AI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert QA analyst. Provide concise, actionable test scenario suggestions."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=1000,
                temperature=0.7
            )
            
            suggestions_text = response.choices[0].message.content.strip()
            
            # Parse suggestions into list
            suggestions = []
            for line in suggestions_text.split('\n'):
                line = line.strip()
                if line and not line.startswith('#'):
                    # Remove bullet points and numbers
                    cleaned = line.lstrip('- ').lstrip('* ').lstrip('0123456789. ')
                    if cleaned:
                        suggestions.append(cleaned)
            
            logger.info(f"Generated {len(suggestions)} scenario suggestions")
            return suggestions
            
        except Exception as e:
            logger.error(f"Failed to generate scenario suggestions: {str(e)}")
            return [
                "Add edge case scenario for boundary values",
                "Add negative test for invalid inputs",
                "Add error message validation scenario",
                "Add performance/load test scenario",
                "Add security validation scenario"
            ]
