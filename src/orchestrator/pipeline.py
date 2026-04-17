"""
Pipeline Orchestrator - Main pipeline controller for the agentic QA automation system
Coordinates agents and tools in the test generation and execution workflow
"""
import os
import sys
import logging

# Add project root to path for imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from agents.testcase_agent import TestCaseAgent
from agents.script_agent import ScriptAgent
from agents.analysis_agent import AnalysisAgent
from tools.memory_tool import MemoryTool
from tools.file_tool import FileTool
from tools.test_runner_tool import TestRunnerTool
from tools.report_tool import ReportTool
from tools.jira_tool import JiraTool

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PipelineOrchestrator:
    """Main pipeline orchestrator for agentic QA automation"""
    
    def __init__(self, project_root: str = None):
        """
        Initialize the pipeline orchestrator
        
        Args:
            project_root: Root directory of the project
        """
        if project_root is None:
            # Get the directory containing this file (orchestrator/)
            orchestrator_dir = os.path.dirname(os.path.abspath(__file__))
            # Go up one level to project root
            project_root = os.path.dirname(orchestrator_dir)
        
        self.project_root = project_root
        
        # Initialize tools
        self.memory_tool = MemoryTool()
        self.file_tool = FileTool(project_root)
        self.test_runner_tool = TestRunnerTool(project_root)
        self.report_tool = ReportTool(project_root)
        self.jira_tool = JiraTool()
        
        # Initialize agents
        self.testcase_agent = TestCaseAgent()
        self.script_agent = ScriptAgent()
        self.analysis_agent = AnalysisAgent()
        
        logger.info("Pipeline Orchestrator initialized")
    
    def run_pipeline(self, feature_description: str, 
                     run_tests: bool = False,
                     save_files: bool = True,
                     feature_filename: str = None,
                     script_filename: str = None) -> dict:
        """
        Run the complete agentic pipeline
        
        Flow:
        1. TestCaseAgent generates Gherkin test cases
        2. ScriptAgent generates Playwright scripts
        3. FileTool saves files (if save_files=True)
        4. TestRunnerTool executes tests (if run_tests=True)
        5. JiraTool creates tickets for test failures (if run_tests=True and failures exist)
        6. AnalysisAgent analyzes coverage gaps
        7. MemoryTool stores results
        
        Args:
            feature_description: Description of the feature to test
            run_tests: Whether to execute the generated tests
            save_files: Whether to save generated files
            feature_filename: Custom filename for feature file
            script_filename: Custom filename for script file
        
        Returns:
            Dictionary with pipeline execution results
        """
        logger.info(f"Starting pipeline for feature: {feature_description}")
        
        # Validate input
        if not feature_description or not feature_description.strip():
            error_msg = "Feature description cannot be empty. Please provide a valid feature description or fetch a user story from Jira."
            logger.error(f"Validation failed: {error_msg}")
            return {
                "feature": feature_description,
                "steps": [],
                "success": False,
                "error": error_msg
            }
        
        results = {
            "feature": feature_description,
            "steps": [],
            "success": True,
            "run_id": None
        }
        
        try:
            # Step 1: Generate Gherkin test cases
            logger.info("Step 1: Generating Gherkin test cases...")
            step_result = self._step_generate_testcases(feature_description)
            results["steps"].append(step_result)
            
            if not step_result["success"]:
                results["success"] = False
                return results
            
            gherkin_content = step_result["gherkin_content"]
            
            # Step 2: Generate Playwright scripts
            logger.info("Step 2: Generating Playwright scripts...")
            step_result = self._step_generate_scripts(gherkin_content)
            results["steps"].append(step_result)
            
            if not step_result["success"]:
                results["success"] = False
                return results
            
            script_content = step_result["script_content"]
            
            # Step 3: Save files
            if save_files:
                logger.info("Step 3: Saving generated files...")
                step_result = self._step_save_files(
                    feature_description,
                    gherkin_content,
                    script_content,
                    feature_filename,
                    script_filename
                )
                results["steps"].append(step_result)
                
                if not step_result["success"]:
                    results["success"] = False
                    return results
            
            # Step 4: Run tests
            test_results = None
            if run_tests:
                logger.info("Step 4: Running tests...")
                step_result = self._step_run_tests(script_filename)
                results["steps"].append(step_result)
                test_results = step_result.get("test_results")
                
                if not step_result["success"]:
                    logger.warning("Tests failed, but continuing pipeline...")
            
            # Step 5: Create Jira tickets for failures
            jira_tickets = []
            if run_tests and test_results and not step_result.get("success", True):
                logger.info("Step 5: Creating Jira tickets for test failures...")
                step_result = self._step_create_jira_tickets(feature_description, test_results)
                results["steps"].append(step_result)
                jira_tickets = step_result.get("jira_tickets", [])
            
            # Step 6: Analyze coverage
            logger.info("Step 6: Analyzing coverage gaps...")
            step_result = self._step_analyze_coverage(
                feature_description,
                gherkin_content,
                test_results
            )
            results["steps"].append(step_result)
            
            coverage_analysis = step_result.get("coverage_analysis")
            
            # Step 7: Store in memory
            logger.info("Step 7: Storing results in memory...")
            step_result = self._step_store_memory(
                feature_description,
                gherkin_content,
                script_content,
                test_results,
                coverage_analysis
            )
            results["steps"].append(step_result)
            
            results["run_id"] = step_result.get("run_id")
            
            # Step 8: Generate reports
            logger.info("Step 8: Generating reports...")
            if test_results:
                step_result = self._step_generate_reports(
                    test_results,
                    feature_description
                )
                results["steps"].append(step_result)
            
            logger.info("Pipeline completed successfully")
            
        except Exception as e:
            import traceback
            error_msg = str(e)
            stack_trace = traceback.format_exc()
            logger.error(f"Pipeline failed: {error_msg}\nStack trace:\n{stack_trace}")
            results["success"] = False
            results["error"] = error_msg
            results["stack_trace"] = stack_trace
        
        return results
    
    def _step_generate_testcases(self, feature_description: str) -> dict:
        """Step 1: Generate Gherkin test cases"""
        try:
            existing_features = self.file_tool.list_feature_files()
            gherkin_content = self.testcase_agent.generate(
                feature_description,
                existing_features
            )
            
            # Validate
            validation = self.testcase_agent.validate_gherkin(gherkin_content)
            
            return {
                "step": "generate_testcases",
                "success": True,
                "gherkin_content": gherkin_content,
                "validation": validation
            }
            
        except Exception as e:
            import traceback
            error_msg = str(e)
            stack_trace = traceback.format_exc()
            logger.error(f"Failed to generate test cases: {error_msg}\nStack trace:\n{stack_trace}")
            return {
                "step": "generate_testcases",
                "success": False,
                "error": error_msg,
                "stack_trace": stack_trace
            }
    
    def _step_generate_scripts(self, gherkin_content: str) -> dict:
        """Step 2: Generate Playwright scripts"""
        try:
            # Read existing page objects for reference
            page_objects_path = os.path.join(
                self.project_root, "tests", "playwright", "page_objects.py"
            )
            existing_page_objects = None
            if os.path.exists(page_objects_path):
                with open(page_objects_path, 'r') as f:
                    existing_page_objects = f.read()
            
            script_content = self.script_agent.generate(
                gherkin_content,
                existing_page_objects
            )
            
            # Validate
            validation = self.script_agent.validate_script(script_content)
            
            return {
                "step": "generate_scripts",
                "success": True,
                "script_content": script_content,
                "validation": validation
            }
            
        except Exception as e:
            logger.error(f"Failed to generate scripts: {str(e)}")
            return {
                "step": "generate_scripts",
                "success": False,
                "error": str(e)
            }
    
    def _step_save_files(self, feature_description: str, 
                        gherkin_content: str, script_content: str,
                        feature_filename: str = None, 
                        script_filename: str = None) -> dict:
        """Step 3: Save generated files"""
        try:
            # Generate filenames if not provided
            if not feature_filename:
                # Remove invalid characters and replace spaces with underscores
                import re
                feature_filename = re.sub(r'[^\w\s-]', '', feature_description)  # Remove special chars
                feature_filename = feature_filename.replace(" ", "_").lower()  # Replace spaces
                feature_filename = feature_filename.replace("\n", "_").replace("\r", "_")  # Remove newlines
                feature_filename = re.sub(r'_+', '_', feature_filename)  # Replace multiple underscores with single
                feature_filename = feature_filename.strip('_')  # Remove leading/trailing underscores
            
            if not script_filename:
                script_filename = f"test_{feature_filename}"
            
            # Save feature file
            feature_path = self.file_tool.save_feature_file(
                feature_filename,
                gherkin_content
            )
            
            # Save script file
            script_path = self.file_tool.save_test_script(
                script_filename,
                script_content
            )
            
            return {
                "step": "save_files",
                "success": True,
                "feature_path": feature_path,
                "script_path": script_path
            }
            
        except Exception as e:
            import traceback
            error_msg = str(e)
            stack_trace = traceback.format_exc()
            logger.error(f"Failed to save files: {error_msg}\nStack trace:\n{stack_trace}")
            return {
                "step": "save_files",
                "success": False,
                "error": error_msg,
                "stack_trace": stack_trace
            }
    
    def _step_run_tests(self, script_filename: str = None) -> dict:
        """Step 4: Run tests"""
        try:
            # Check if script file exists if specified
            if script_filename:
                # Ensure .py extension
                if not script_filename.endswith('.py'):
                    script_filename += '.py'
                
                # Check if file exists
                script_path = os.path.join(self.tests_dir, script_filename)
                if not os.path.exists(script_path):
                    logger.error(f"Test script not found: {script_path}")
                    return {
                        "step": "run_tests",
                        "success": False,
                        "error": f"Test script not found: {script_filename}"
                    }
                
                logger.info(f"Running test script: {script_filename}")
                test_results = self.test_runner_tool.run(script_filename)
            else:
                logger.info("Running all tests")
                test_results = self.test_runner_tool.run()
            
            return {
                "step": "run_tests",
                "success": test_results["success"],
                "test_results": test_results,
                "error": test_results.get("stderr") or "Tests failed" if not test_results["success"] else None
            }
            
        except Exception as e:
            import traceback
            error_msg = str(e)
            stack_trace = traceback.format_exc()
            logger.error(f"Failed to run tests: {error_msg}\nStack trace:\n{stack_trace}")
            return {
                "step": "run_tests",
                "success": False,
                "error": error_msg if error_msg else "Unknown error occurred during test execution",
                "stack_trace": stack_trace
            }
    
    def _step_create_jira_tickets(self, feature_description: str, test_results: dict) -> dict:
        """Step 5: Create Jira tickets for test failures"""
        try:
            jira_tickets = []
            
            # Check if there are failed tests
            if test_results and isinstance(test_results, dict):
                test_result_data = test_results.get('test_results', {})
                failed_tests = test_result_data.get('failed', [])
                
                if failed_tests:
                    project_key = os.getenv('JIRA_PROJECT_KEY', 'TEST')
                    
                    for failed_test in failed_tests:
                        test_name = failed_test.get('name', 'Unknown Test')
                        error_message = failed_test.get('error', 'Unknown error')
                        
                        # Create Jira ticket for each failed test
                        issue_key = self.jira_tool.create_test_failure_ticket(
                            test_name=test_name,
                            error_message=error_message,
                            feature=feature_description,
                            project_key=project_key
                        )
                        
                        if issue_key:
                            jira_tickets.append({
                                'test_name': test_name,
                                'issue_key': issue_key
                            })
                            logger.info(f"Created Jira ticket {issue_key} for failed test: {test_name}")
                
                # Add test results as comment to all created tickets
                for ticket in jira_tickets:
                    self.jira_tool.add_test_results_comment(ticket['issue_key'], test_results)
            
            return {
                "step": "create_jira_tickets",
                "success": True,
                "jira_tickets": jira_tickets
            }
            
        except Exception as e:
            logger.error(f"Failed to create Jira tickets: {str(e)}")
            return {
                "step": "create_jira_tickets",
                "success": False,
                "error": str(e)
            }
    
    def _step_analyze_coverage(self, feature_description: str,
                               gherkin_content: str,
                               test_results: dict = None) -> dict:
        """Step 6: Analyze coverage gaps"""
        try:
            existing_features = self.file_tool.list_feature_files()
            
            coverage_analysis = self.analysis_agent.analyze_coverage(
                feature_description,
                gherkin_content,
                test_results,
                existing_features
            )
            
            return {
                "step": "analyze_coverage",
                "success": True,
                "coverage_analysis": coverage_analysis
            }
            
        except Exception as e:
            logger.error(f"Failed to analyze coverage: {str(e)}")
            return {
                "step": "analyze_coverage",
                "success": False,
                "error": str(e)
            }
    
    def _step_store_memory(self, feature_description: str,
                          gherkin_content: str,
                          script_content: str,
                          test_results: dict = None,
                          coverage_analysis: str = None) -> dict:
        """Step 6: Store results in memory"""
        try:
            # Format execution result
            execution_result = None
            if test_results:
                execution_result = str(test_results.get("stats", {}))
            
            run_id = self.memory_tool.store(
                feature=feature_description,
                test_cases=gherkin_content,
                scripts=script_content,
                execution_result=execution_result,
                coverage_analysis=coverage_analysis
            )
            
            return {
                "step": "store_memory",
                "success": True,
                "run_id": run_id
            }
            
        except Exception as e:
            logger.error(f"Failed to store memory: {str(e)}")
            return {
                "step": "store_memory",
                "success": False,
                "error": str(e)
            }
    
    def _step_generate_reports(self, test_results: dict, 
                               feature_description: str) -> dict:
        """Step 7: Generate reports"""
        try:
            # Generate HTML report
            html_path = self.report_tool.generate_html_summary(
                test_results,
                feature_description
            )
            
            # Generate text summary
            text_summary = self.report_tool.generate_text_summary(
                test_results,
                feature_description
            )
            
            return {
                "step": "generate_reports",
                "success": True,
                "html_report": html_path,
                "text_summary": text_summary
            }
            
        except Exception as e:
            logger.error(f"Failed to generate reports: {str(e)}")
            return {
                "step": "generate_reports",
                "success": False,
                "error": str(e)
            }
    
    def print_results(self, results: dict):
        """Print pipeline execution results"""
        print("\n" + "="*60)
        print("PIPELINE EXECUTION RESULTS")
        print("="*60)
        print(f"Feature: {results['feature']}")
        print(f"Status: {'✓ SUCCESS' if results['success'] else '✗ FAILED'}")
        print(f"Run ID: {results.get('run_id', 'N/A')}")
        print("="*60)
        
        for step in results['steps']:
            status = "✓" if step['success'] else "✗"
            print(f"{status} {step['step']}")
            
            if not step['success']:
                print(f"  Error: {step.get('error', 'Unknown error')}")
        
        print("="*60)
        
        # Print coverage analysis if available
        for step in results['steps']:
            if step['step'] == 'analyze_coverage' and step.get('success'):
                print("\nCOVERAGE ANALYSIS:")
                print("-"*60)
                print(step.get('coverage_analysis', 'No analysis available'))
                print("-"*60)
        
        # Print test results if available
        for step in results['steps']:
            if step['step'] == 'run_tests' and step.get('success'):
                test_results = step.get('test_results', {})
                stats = test_results.get('stats', {})
                print("\nTEST RESULTS:")
                print("-"*60)
                print(f"Total:  {stats.get('total', 0)}")
                print(f"Passed: {stats.get('passed', 0)}")
                print(f"Failed: {stats.get('failed', 0)}")
                print(f"Skipped: {stats.get('skipped', 0)}")
                print("-"*60)
